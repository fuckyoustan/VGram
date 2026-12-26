import os
import re
import sys
from pathlib import Path


def beta_code(run: int) -> int:
    code = 74219 + 10 * run
    if run < 1 or code > 2_100_000_000:
        raise ValueError('Nomor build Beta di luar batas Android')
    return code


def verify_beta(run: int, badging: str, certificates: str, expected: str) -> None:
    package = re.findall(r"^package: name='([^']+)' versionCode='(\d+)'", badging, re.M)
    if package != [('com.vgram.app.beta', str(beta_code(run)))]:
        raise ValueError('Paket atau versionCode Beta salah')
    signers = re.findall(r'^Signer #(\d+) certificate SHA-256 digest: (.*)$', certificates, re.M)
    if not re.fullmatch('[0-9a-fA-F]{64}', expected) or signers != [('1', expected.lower())]:
        raise ValueError('Sertifikat Beta hilang, berubah atau ganda')


if __name__ == '__main__':
    number = int(os.environ['GITHUB_RUN_NUMBER'])
    if sys.argv[1:] == ['--base']:
        print(beta_code(number) // 10)
    else:
        badging_file, signer_file = sys.argv[1:]
        verify_beta(number, Path(badging_file).read_text(), Path(signer_file).read_text(),
                    os.environ['EXPECTED_NIGHTLY_SIGNER_SHA256'])
        print(f'VersionCode Beta {beta_code(number)} dan sertifikat sesuai.')
