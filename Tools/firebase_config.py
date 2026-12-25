import argparse
import json
import os
from pathlib import Path
import sys


def validate(config: dict, package: str) -> None:
    if isinstance(config, dict) and 'private_key' not in config and config.get('type') != 'service_account':
        for client in config.get('client') or []:
            try:
                if client['client_info']['android_client_info']['package_name'] == package:
                    return
            except (TypeError, KeyError):
                continue
    raise ValueError('Expected Firebase Android client for ' + package)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('package')
    parser.add_argument('--install', action='store_true')
    args = parser.parse_args()
    path = Path('TMessagesProj_App/google-services.json')
    try:
        raw = os.environ['GOOGLE_SERVICES_JSON'] if args.install else path.read_text(encoding='utf-8')
        validate(json.loads(raw), args.package)
        if args.install:
            with path.open('x', encoding='utf-8') as f:
                print('created=true', flush=True)
                f.write(raw)
    except FileExistsError:
        sys.exit('Refusing to overwrite local Firebase config.')
    except (OSError, ValueError, TypeError, KeyError):
        sys.exit('Missing or invalid Firebase client configuration for ' + args.package)


if __name__ == '__main__':
    main()
