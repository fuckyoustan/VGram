import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from Tools.firebase_config import validate


class FirebaseConfigTest(unittest.TestCase):
    def test_package(self):
        package = 'com.telegrammiuix.beta'
        data = {'client': [{'client_info': {'android_client_info': {'package_name': package}}}]}
        validate(data, package)
        for config in ({}, data, {'client': None}, {'client': [None]}, ['wrong']):
            with self.assertRaises(ValueError):
                validate(config, 'com.telegrammiuix')
        with self.assertRaises(ValueError):
            validate(dict(data, private_key='forbidden'), package)

    def test_existing_config_survives_failure(self):
        script = Path('Tools/firebase_config.py').resolve()
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory, 'TMessagesProj_App/google-services.json')
            config.parent.mkdir()
            config.write_bytes(b'private local file')
            client = {'client_info': {'android_client_info': {'package_name': 'com.telegrammiuix.beta'}}}
            env = dict(os.environ, GOOGLE_SERVICES_JSON=json.dumps({'client': [client]}))
            result = subprocess.run([sys.executable, script, 'com.telegrammiuix.beta', '--install'],
                                    cwd=directory, env=env, capture_output=True)
            self.assertNotEqual(0, result.returncode)
            self.assertEqual(b'private local file', config.read_bytes())
            self.assertNotIn(b'private local file', result.stderr)
            self.assertNotIn(b'created=true', result.stdout)
            self.assertIn(b'Refusing to overwrite', result.stderr)
