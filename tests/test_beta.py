import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from Tools.beta_guard import beta_code, verify_beta


class BetaTest(unittest.TestCase):
    badging = "package: name='com.vgram.app.beta' versionCode='74329' versionName='13.4.6'"
    fingerprint = 'a1' * 32
    cert = 'Signer #1 certificate SHA-256 digest: ' + fingerprint

    def test_version_increases_and_retry_is_stable(self):
        self.assertEqual(beta_code(11), 74329)
        self.assertEqual(beta_code(12), 74339)
        self.assertEqual(beta_code(11), 74329)
        for run in (0, -1, 210000000):
            with self.assertRaises(ValueError):
                beta_code(run)

    def test_only_the_pinned_signer_and_expected_version_pass(self):
        verify_beta(11, self.badging, self.cert, self.fingerprint.upper())
        for badging, cert, pin in [
            (self.badging.replace('74329', '74219'), self.cert, self.fingerprint),
            (self.badging.replace('.beta', ''), self.cert, self.fingerprint),
            ('', self.cert, self.fingerprint),
            (self.badging, '', self.fingerprint),
            (self.badging, self.cert, ''),
            (self.badging, self.cert, 'ab' * 32),
            (self.badging, self.cert + '\n' + self.cert.replace('#1', '#2'), self.fingerprint),
        ]:
            with self.subTest(badging=badging, cert=cert, pin=pin), self.assertRaises(ValueError):
                verify_beta(11, badging, cert, pin)

    def test_missing_config_and_failed_build_never_leave_a_key(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory, 'started')
            settings = dict(NIGHTLY_KEYSTORE_BASE64='dGVzdA==', NIGHTLY_STORE_PASSWORD='store',
                            NIGHTLY_KEY_PASSWORD='key', NIGHTLY_KEY_ALIAS='alias',
                            EXPECTED_NIGHTLY_SIGNER_SHA256=self.fingerprint)
            for missing in [*settings, None]:
                with self.subTest(missing=missing):
                    env = dict(PATH=os.environ['PATH'], RUNNER_TEMP=directory, GITHUB_RUN_NUMBER='11', **settings)
                    env.pop(missing, None)
                    result = subprocess.run(['bash', 'Tools/build_beta.sh', 'bash', '-ec',
                        'test -s "$ORG_GRADLE_PROJECT_NIGHTLY_STORE_FILE"; '
                        'test "$ORG_GRADLE_PROJECT_BETA_VERSION_BASE" = 7432; '
                        'touch "$RUNNER_TEMP/started"; exit 17'], env=env)
                    self.assertNotEqual(result.returncode, 0)
                    if missing is None:
                        self.assertEqual(result.returncode, 17)
                        marker.unlink()
                    self.assertEqual(list(Path(directory).iterdir()), [])
