"""Prepare Windows x64 payloads and GitHub-mode CyInstaller releases locally.

No publication, credential lookup or application launch is performed.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from verify_documentation import verify as verify_documentation

ROOT = Path(__file__).resolve().parents[1]
MAX_SIZE = 256 * 1024 * 1024


def version():
    return re.search(r'project\(CyCodeReader VERSION (\d+\.\d+\.\d+)',
                     (ROOT / 'CMakeLists.txt').read_text('utf-8')).group(1)


def find_cmake(build):
    candidate = shutil.which('cmake')
    if candidate:
        return candidate
    cache = (build / 'CMakeCache.txt').read_text('utf-8')
    return re.search(r'^CMAKE_COMMAND:INTERNAL=(.+)$', cache, re.M).group(1).strip()


def allowed(name):
    parts = name.split('/')
    if not name or len(name) > 240 or any(not p or p in {'.', '..', '.CyDocBuild'} or p[-1] in '. ' for p in parts):
        return False
    for part in parts:
        if any(ord(c) < 32 or ord(c) >= 127 or c in '\\:<>"|?*' for c in part):
            return False
        stem = part.split('.')[0].upper()
        if stem in {'CON', 'PRN', 'AUX', 'NUL'} or re.fullmatch(r'(COM|LPT)[0-9]', stem):
            return False
    return (name in {'CyCodeReader.exe', 'CyCodeReader', 'portable.flag',
                     'installed.flag', 'package-files.json', 'LICENSE', 'COPYRIGHT', 'libCyInsightLib.so',
                     'THIRD_PARTY_NOTICES.md'} or
            (len(parts) == 1 and name.endswith('.dll')) or
            (len(parts) > 1 and parts[0] in {'locales', 'licenses', 'plugins', 'app', 'help', 'Documentation'}) or
            name in {'fonts/JetBrainsMono-Regular.ttf', 'icons/CyCodeReader.png', 'icons/CyCodeReader.ico',
                     'icons/CyCodeReader-document.png', 'icons/CyCodeReader-document.ico'})


def files_in(stage):
    files = []
    for file in sorted(stage.rglob('*')):
        if file.is_symlink():
            raise RuntimeError('Package must not contain symlinks')
        if file.is_dir():
            continue
        name = file.relative_to(stage).as_posix()
        if not allowed(name):
            raise RuntimeError(f'Unexpected package file: {name}')
        files.append(name)
    if len(files) > 4096 or sum((stage / name).stat().st_size for name in files) > MAX_SIZE:
        raise RuntimeError('Package exceeds native updater limits')
    if len({name.lower() for name in files}) != len(files):
        raise RuntimeError('Case-insensitive package path collision')
    return sorted(files)


def write_manifest(stage, app_version):
    verify_documentation(stage / 'Documentation')
    if not (stage/'app/cycodereader_cli.exe').is_file():raise RuntimeError('Native Reader CLI is missing')
    files = sorted(set(files_in(stage)) | {'package-files.json'})
    (stage / 'package-files.json').write_text(
        json.dumps({'version': app_version, 'files': files}, indent=2) + '\n', 'utf-8')
    return files_in(stage)


def validate_build(info, app_version, configuration, require_public_updates=False, platform="Windows"):
    if info['version'] != app_version or info['platform'] != platform or info['architecture'] != 'x64':
        raise RuntimeError('Package requires a matching '+platform+' x64 build')
    if configuration != 'Release':
        raise RuntimeError('Only Release builds may be packaged')
    if require_public_updates and info.get('publicUpdates') != 'ON':
        raise RuntimeError('Public release packages require a build with --public-updates')


def engine_binaries(directory):
    """Accept only engine bytes from the reviewed official release."""
    receipt = json.loads((directory / 'engine-receipt.json').read_text(encoding='utf-8'))
    lock = json.loads((ROOT / 'cyinstaller-source.lock.json').read_text(encoding='utf-8'))
    if receipt.get('revision') != lock['revision']:
        raise RuntimeError('CyInstaller revision mismatch')
    names=set(receipt.get('binaries', {}))
    if names not in ({'cyinstall.exe','cyinstall-ui.exe'}, {'cyinstall','cyinstall-ui'}):
        raise RuntimeError('Both native CyInstaller tools are required')
    for name, expected in receipt['binaries'].items():
        if Path(name).name != name or hashlib.sha256((directory / name).read_bytes()).hexdigest() != expected:
            raise RuntimeError('CyInstaller binary SHA-256 mismatch')
    return directory


def publisher_configured(manifest):
    return manifest.get('signing') == {'mode': 'github'}


def release_command(engine, manifest, stage, portable_stage, app_version, output, previous=None, platform='win-x64'):
    command = [str(engine / ('cyinstall.exe' if platform.startswith('win-') else 'cyinstall')), 'release',
               '--manifest', str(manifest), '--changelog', str(ROOT / 'CHANGELOG.md'),
               '--app-dir', str(stage), '--portable-app-dir', str(portable_stage),
               '--version', app_version, '--platform', platform, '--out', str(output)]
    if previous:
        previous = previous.resolve()
        metadata = json.loads(previous.read_text(encoding='utf-8'))
        if metadata.get('app_id') != 'mrmybal.cycodereader':
            raise RuntimeError('Previous update metadata belongs to another application')
        command.extend(['--previous', str(previous)])
    return command


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', type=Path, default=ROOT / 'runtime/build-cyinstaller-vs')
    parser.add_argument('--configuration', default='Release')
    parser.add_argument('--output', type=Path, default=ROOT / 'runtime/releases/0.1.11-win')
    parser.add_argument('--engine', type=Path, default=ROOT / 'runtime/build-cyinstaller-source-vs/bin/Release')
    parser.add_argument('--previous', type=Path)
    parser.add_argument('--require-public-updates', action='store_true')
    args = parser.parse_args()
    build, output = args.build.resolve(), args.output.resolve()
    info = json.loads((build / 'distribution-build.json').read_text(encoding='utf-8'))
    app_version = version()
    validate_build(info, app_version, args.configuration, True)
    if output.exists() and any(output.iterdir()):
        raise RuntimeError('Select a new empty output directory')
    manifest_data = json.loads((ROOT / '.cyinstaller/cyinstaller.json').read_text(encoding='utf-8'))
    if not publisher_configured(manifest_data):
        raise RuntimeError('This distribution explicitly requires signing.mode github')
    engine = engine_binaries(args.engine.resolve())
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='reader-package-', dir=output.parent) as temporary:
        work = Path(temporary)
        stage = work / 'installed'
        subprocess.run([find_cmake(build), '--install', str(build), '--config', args.configuration,
                        '--prefix', str(stage)], check=True)
        for name in ('CyCodeReader.exe', 'app/cycodereader_cli.exe', 'msvcp140.dll', 'vcruntime140.dll',
                     'app/msvcp140.dll', 'app/vcruntime140.dll', 'plugins/reader_git_plugin.dll'):
            if not (stage / name).is_file(): raise RuntimeError('Incomplete payload: ' + name)
        if (stage / '_cyinstall').exists() or (stage / 'CyCodeReaderUpdater.exe').exists():
            raise RuntimeError('Payload contains obsolete or fabricated update metadata')
        (stage / 'installed.flag').write_text('CyCodeReader installed\n', encoding='utf-8')
        write_manifest(stage, app_version)
        portable = work / 'portable'
        shutil.copytree(stage, portable)
        (portable / 'installed.flag').unlink()
        (portable / 'portable.flag').write_text('CyCodeReader portable\n', encoding='utf-8')
        write_manifest(portable, app_version)
        config = work / 'configuration';(config / 'assets').mkdir(parents=True)
        shutil.copyfile(ROOT / 'icons/CyCodeReader.ico', config / 'assets/CyCodeReader.ico')
        shutil.copyfile(ROOT / 'LICENSE', config / 'assets/LICENSE.txt')
        manifest = config / 'cyinstaller.json'
        manifest.write_text(json.dumps(manifest_data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        command = release_command(engine, manifest, stage, portable, app_version, output, args.previous)
        subprocess.run([str(engine / 'cyinstall.exe'), 'manifest', 'validate', str(manifest)], check=True)
        subprocess.run(command, check=True)
    expected = ['update.json', 'cyinstaller.json', 'cyinstall-win-x64.zip',
                f'CyCodeReader-{app_version}-win-x64.zip', f'CyCodeReader-{app_version}-win-x64-setup.exe',
                'CyCodeReader-win-x64-websetup.exe', f'CyCodeReader-{app_version}-win-x64-portable.zip',
                f'CyCodeReader-{app_version}-win-x64-portable-payload.zip', 'SHA256SUMS.txt']
    if any(not (output / name).is_file() for name in expected): raise RuntimeError('Incomplete CyInstaller release')
    if (output / 'update.json.sig').exists(): raise RuntimeError('GitHub mode must not advertise an Ed25519 signature')
    print(f'Generated Windows x64 installed and autonomous portable artifacts: {output}')


if __name__ == '__main__':
    main()
