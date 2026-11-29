"""Build the locked standalone CyInstaller tools; never run them or their tests."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'cyinstaller-source.lock.json'


def source_digest(source):
    digest = hashlib.sha256()
    for path in sorted(p for p in source.rglob('*') if p.is_file()):
        relative = path.relative_to(source).as_posix()
        digest.update(relative.encode('utf-8') + b'\0' + path.read_bytes() + b'\0')
    return digest.hexdigest()


def resolve_source(local=None):
    lock = json.loads(LOCK.read_text(encoding='utf-8'))
    revision = lock['revision']
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise RuntimeError('CyInstaller requires a full immutable Git revision')
    source = ROOT / 'runtime/deps' / ('cyinstaller-' + revision[:12])
    marker = source.with_suffix('.json')
    if source.exists():
        recorded = json.loads(marker.read_text(encoding='utf-8'))
        if recorded.get('revision') != revision or recorded.get('sha256') != source_digest(source):
            raise RuntimeError('CyInstaller cache changed; preserve it and select another build cache')
        return source
    parent = source.parent
    parent.mkdir(parents=True, exist_ok=True)
    local = (local or ROOT.parent / 'CyInstaller').resolve()
    with tempfile.TemporaryDirectory(prefix='cyinstaller-source-', dir=parent) as temporary:
        temporary = Path(temporary)
        if not (local / '.git').exists():
            local = temporary / 'repository'
            subprocess.run(['git', 'clone', '--no-checkout', '--filter=blob:none', lock['repository'], str(local)], check=True)
        git = ['git', '-c', f'safe.directory={local.as_posix()}', '-C', str(local)]
        found = subprocess.check_output(git + ['rev-parse', revision + '^{commit}'], text=True).strip()
        if found != revision:
            raise RuntimeError('The locked CyInstaller commit is unavailable')
        archive = temporary / 'source.tar'
        subprocess.run(git + ['archive', '--format=tar', '--output=' + str(archive), revision], check=True)
        unpacked = temporary / 'source'
        unpacked.mkdir()
        with tarfile.open(archive) as tar:
            for member in tar.getmembers():
                target = (unpacked / member.name).resolve()
                if not target.is_relative_to(unpacked) or not (member.isfile() or member.isdir()):
                    raise RuntimeError('Unsafe CyInstaller source archive')
            tar.extractall(unpacked, filter='data')
        digest = source_digest(unpacked)
        unpacked.rename(source)
        marker.write_text(json.dumps(dict(revision=revision, sha256=digest), indent=2) + '\n', encoding='utf-8')
    return source


def cmake_program():
    if program := shutil.which('cmake'):
        return program
    cache = ROOT / 'runtime/build-cyinstaller-vs/CMakeCache.txt'
    if cache.is_file():
        return re.search(r'^CMAKE_COMMAND:INTERNAL=(.+)$', cache.read_text(encoding='utf-8'), re.M).group(1).strip()
    raise RuntimeError('Install CMake 3.24+ first')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Local Git source; only the locked commit is archived')
    parser.add_argument('--build-dir', type=Path, default=ROOT / 'runtime/build-cyinstaller-source-vs')
    args = parser.parse_args()
    source = resolve_source(args.source)
    build = args.build_dir.resolve()
    build.mkdir(parents=True, exist_ok=True)
    cmake = cmake_program()
    generator = ['-G', 'Visual Studio 17 2022', '-A', 'x64'] if os.name == 'nt' else ['-G', 'Ninja']
    commands = [[cmake, '-S', str(source), '-B', str(build), *generator,
                 '-DCMAKE_BUILD_TYPE=Release', '-DCYI_BUILD_TESTS=OFF', '-DCYI_BUILD_UI=ON'],
                [cmake, '--build', str(build), '--config', 'Release', '--target', 'cyinstall', 'cyinstall-ui', '--parallel', '4']]
    log = build / 'build.log'
    with log.open('w', encoding='utf-8') as stream:
        for command in commands:
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT)
            stream.flush()
            if result.returncode:
                print('\n'.join(log.read_text(encoding='utf-8', errors='replace').splitlines()[-30:]))
                return result.returncode
    binaries = build / 'bin' / 'Release' if os.name == 'nt' else build / 'bin'
    for name in ('cyinstall', 'cyinstall-ui'):
        if not (binaries / (name + ('.exe' if os.name == 'nt' else ''))).is_file():
            raise RuntimeError('CyInstaller executable missing')
    lock = json.loads(LOCK.read_text(encoding='utf-8'))
    artifacts = {name + ('.exe' if os.name == 'nt' else ''): hashlib.sha256((binaries / (name + ('.exe' if os.name == 'nt' else ''))).read_bytes()).hexdigest() for name in ('cyinstall', 'cyinstall-ui')}
    (binaries / 'engine-receipt.json').write_text(json.dumps(dict(revision=lock['revision'], binaries=artifacts), indent=2) + '\n', encoding='utf-8')
    print(f'CyInstaller {lock["revision"]} built in {binaries}; tools and tests were not executed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
