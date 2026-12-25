import os
import subprocess
import sys


def check_release(tag, sha, refs, releases):
    ref = f'refs/tags/{tag}'
    target = refs.get(ref + '^{}', refs.get(ref))
    if target is not None and target != sha:
        raise ValueError(f'Tag {tag} menunjuk ke commit lain.')
    if tag in releases:
        raise ValueError(f'Rilis {tag} sudah ada.')


if __name__ == '__main__':
    tag = os.environ['TAG']
    remote = subprocess.check_output(['git', 'ls-remote', '--tags', 'origin',
                                      f'refs/tags/{tag}', f'refs/tags/{tag}^{{}}'], text=True)
    refs = {ref: sha for sha, ref in (line.split() for line in remote.splitlines())}
    releases = subprocess.check_output(['gh', 'api', '--paginate', 'repos/{owner}/{repo}/releases',
                                        '--jq', '.[].tag_name'], text=True)
    try:
        check_release(tag, os.environ['GITHUB_SHA'], refs, releases.splitlines())
    except ValueError as error:
        sys.exit(str(error))
