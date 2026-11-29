"""Produce Linux .run/.deb and autonomous portable packages with verified CyInstaller."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from package_windows import ROOT, version, files_in, engine_binaries, release_command, publisher_configured, validate_build
from verify_documentation import verify


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build',type=Path,required=True)
    parser.add_argument('--engine',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    build,output=args.build.resolve(),args.output.resolve()
    if output.exists() and any(output.iterdir()):raise RuntimeError('Use an empty release output')
    info=json.loads((build/'distribution-build.json').read_text(encoding='utf-8'))
    validate_build(info,version(),'Release',True,platform='Linux')
    cache=(build/'CMakeCache.txt').read_text(encoding='utf-8')
    if 'CMAKE_BUILD_TYPE:STRING=Release' not in cache:raise RuntimeError('Linux packages require a Release build')
    engine=engine_binaries(args.engine.resolve())
    manifest_data=json.loads((ROOT/'.cyinstaller/cyinstaller.json').read_text(encoding='utf-8'))
    if not publisher_configured(manifest_data):raise RuntimeError('Explicit signing.mode github is required')
    output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='linux-package-',dir=output.parent) as temporary:
        work=Path(temporary);stage=work/'installed'
        subprocess.run(['cmake','--install',str(build),'--prefix',str(stage),'--strip'],check=True)
        for name in ('CyCodeReader','app/cycodereader_cli','plugins/reader_git_plugin.so'):
            if not (stage/name).is_file():raise RuntimeError('Missing Linux binary '+name)
        verify(stage/'Documentation')
        if (stage/'_cyinstall').exists():raise RuntimeError('Do not fabricate engine receipts')
        (stage/'installed.flag').write_text('CyCodeReader installed\n',encoding='utf-8')
        files_in(stage)
        portable=work/'portable';shutil.copytree(stage,portable)
        (portable/'installed.flag').unlink();(portable/'portable.flag').write_text('CyCodeReader portable\n',encoding='utf-8')
        config=work/'configuration';(config/'assets').mkdir(parents=True)
        shutil.copyfile(ROOT/'icons/CyCodeReader.ico',config/'assets/CyCodeReader.ico')
        shutil.copyfile(ROOT/'LICENSE',config/'assets/LICENSE.txt')
        manifest=config/'cyinstaller.json';manifest.write_text(json.dumps(manifest_data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        subprocess.run([str(engine/'cyinstall'),'manifest','validate',str(manifest)],check=True)
        subprocess.run(release_command(engine,manifest,stage,portable,version(),output,platform='linux-x64'),check=True)
    for suffix in ('.zip','-setup.run','.deb','-portable.zip','-portable-payload.zip'):
        if not (output/f'CyCodeReader-{version()}-linux-x64{suffix}').is_file():raise RuntimeError('Incomplete Linux release '+suffix)
    print('Linux setup, Debian package and portable generated in '+str(output))


if __name__=='__main__':main()
