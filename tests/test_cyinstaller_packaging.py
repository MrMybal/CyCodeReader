"""Source/data packaging guards; no generated native executable is launched."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import package_windows as package
import build_cyinstaller as engine

ROOT = Path(__file__).resolve().parents[1]


class InstallerPackaging(unittest.TestCase):
    def test_manifest_identity_storage_and_scope(self):
        manifest = json.loads((ROOT / '.cyinstaller/cyinstaller.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['app']['id'], 'mrmybal.cycodereader')
        self.assertEqual(manifest['source']['github'], 'MrMybal/CyCodeReader')
        self.assertEqual(manifest['platforms']['windows']['main_executable'], 'CyCodeReader.exe')
        self.assertEqual(manifest['install']['scopes'], ['user'])
        self.assertEqual(manifest['app']['name'], 'CyCodeReader')
        self.assertNotIn('default_dir', manifest['install'])
        self.assertTrue(manifest['install']['allow_custom_dir'])
        self.assertTrue(all(item['name']=='CyCodeReader' for item in manifest['integration']['shortcuts']))
        self.assertEqual(manifest['paths']['config'], '{localappdata}/CyCodeReader/reader')
        self.assertEqual(manifest['paths']['data'], '{localappdata}/CyCodeReader/automation')
        self.assertEqual(manifest['files']['mutable'], [])
        self.assertNotIn('legacy', manifest)
        self.assertTrue(manifest['update']['confirm_startup'])
        self.assertFalse(manifest['update']['auto_download'])

    def test_github_mode_is_explicit_and_has_no_key(self):
        self.assertTrue(package.publisher_configured({'signing':{'mode':'github'}}))
        for signing in ({}, {'mode':'ed25519'}, {'mode':'github','publisher_key':'unexpected'}):
            self.assertFalse(package.publisher_configured({'signing':signing}))
        manifest=json.loads((ROOT/'.cyinstaller/cyinstaller.json').read_text(encoding='utf-8'))
        self.assertTrue(package.publisher_configured(manifest))
        self.assertEqual(manifest['portable']['preserve'],['data'])
        self.assertEqual(manifest['portable']['config'],'data/reader')
        self.assertFalse(manifest['linux_packages']['deb']['apt']['enabled'])

    def test_engine_receipt_requires_both_exact_binaries_and_commit(self):
        revision = json.loads((ROOT / 'cyinstaller-source.lock.json').read_text(encoding='utf-8'))['revision']
        with tempfile.TemporaryDirectory() as directory:
            build = Path(directory)
            binaries = build
            binaries.mkdir(parents=True,exist_ok=True)
            names = ('cyinstall.exe', 'cyinstall-ui.exe')
            for name in names:
                (binaries / name).write_bytes(b'non-executable data fixture')
            receipt = dict(revision=revision, binaries={name: hashlib.sha256((binaries / name).read_bytes()).hexdigest() for name in names})
            (build / 'engine-receipt.json').write_text(json.dumps(receipt), encoding='utf-8')
            self.assertEqual(package.engine_binaries(build), binaries)
            (binaries / names[0]).write_bytes(b'changed')
            with self.assertRaises(RuntimeError):
                package.engine_binaries(build)

    def test_release_uses_engine_and_separate_portable_payload_without_key(self):
        command=package.release_command(Path('engine'),Path('manifest'),Path('installed'),Path('portable'),'0.1.11',Path('out'))
        self.assertIn('--portable-app-dir',command)
        self.assertEqual(command[command.index('--portable-app-dir')+1],'portable')
        self.assertNotIn('--key',command)
        with tempfile.TemporaryDirectory() as directory:
            previous=Path(directory)/'update.json'
            previous.write_text(json.dumps({'app_id':'mrmybal.cycodereader'}),encoding='utf-8')
            self.assertIn('--previous',package.release_command(Path('engine'),Path('manifest'),Path('installed'),Path('portable'),'0.1.11',Path('out'),previous))
            previous.write_text('{}',encoding='utf-8')
            with self.assertRaises(RuntimeError):
                package.release_command(Path('engine'),Path('manifest'),Path('installed'),Path('portable'),'0.1.11',Path('out'),previous)

    def test_payload_excludes_retired_engine_and_user_data(self):
        for name in ('CyCodeReaderUpdater.exe', '_cyinstall/app-install.json', 'data/reader/preferences.json', '../outside', 'plugins/NUL.json'):
            self.assertFalse(package.allowed(name), name)
        self.assertTrue(package.allowed('installed.flag'))
        self.assertTrue(package.allowed('licenses/CyInstaller/CLI11-LICENSE.txt'))


if __name__ == '__main__':
    unittest.main()
