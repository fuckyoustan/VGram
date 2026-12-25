import asyncio
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def destination(value):
    value = value.strip()
    if re.fullmatch(r'-?[1-9][0-9]*', value):
        return int(value)
    if re.fullmatch(r'@[A-Za-z][A-Za-z0-9_]{3,31}', value):
        return value
    raise ValueError('TELEGRAM_CHAT_ID')


def delivery_chat(kind, default, private):
    chat = destination(default)
    if kind == 'candidate':
        tester = destination(private)
        if not isinstance(tester, int) or tester <= 0 or tester == chat:
            raise ValueError('TELEGRAM_TEST_CHAT_ID')
        return tester
    if kind not in ('test', 'release'):
        raise ValueError('BUILD_TYPE')
    return chat


def transport(size):
    if size <= 0:
        raise ValueError('APK kosong')
    return 'bot-api' if size <= 50_000_000 else 'mtproto'


def verify_response(response, size):
    document = response.get('result', {}).get('document', {})
    if response.get('ok') is not True or document.get('file_size') != size:
        raise RuntimeError('Telegram tidak mengonfirmasi berkas')


def bot_api(apk, token, chat, caption):
    if not re.fullmatch(r'[0-9]+:[a-zA-Z0-9_-]+', token):
        raise ValueError('TELEGRAM_BOT_TOKEN')
    result = subprocess.run([
        'curl', '--silent', '--fail', '--max-time', '600', '--config', '-',
        '--form-string', f'chat_id={chat}', '--form-string', f'caption={caption}',
        '--form', f'document=@{apk};type=application/vnd.android.package-archive',
    ], input=f'url = "https://api.telegram.org/bot{token}/sendDocument"\n',
        text=True, capture_output=True, check=True)
    verify_response(json.loads(result.stdout), apk.stat().st_size)


async def mtproto(apk, token, chat, caption):
    from telethon import TelegramClient
    from telethon.sessions import MemorySession

    client = TelegramClient(MemorySession(), int(os.environ['TG_API_ID']), os.environ['TG_API_HASH'],
                            receive_updates=False)
    try:
        await client.start(bot_token=token)
        message = await client.send_file(chat, str(apk), caption=caption, parse_mode=None, force_document=True)
        if not message.document or message.document.size != apk.stat().st_size:
            raise RuntimeError('Telegram tidak mengonfirmasi berkas')
    finally:
        await client.disconnect()


def main():
    apk = Path(sys.argv[1])
    method = transport(apk.stat().st_size)
    chat = delivery_chat(os.environ['BUILD_TYPE'], os.environ['TELEGRAM_CHAT_ID'],
                         os.getenv('TELEGRAM_TEST_CHAT_ID', ''))
    token = os.environ['TELEGRAM_BOT_TOKEN'].strip()
    with apk.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    caption = (f"VGram {os.environ['BUILD_TYPE']} #{os.environ['GITHUB_RUN_NUMBER']} · ARM64\n"
               f"{os.environ['GITHUB_REF_NAME']} · {os.environ['GITHUB_SHA'][:7]}\nSHA-256: {digest}")
    print(f'Pengiriman Telegram: {method}')
    if method == 'bot-api':
        bot_api(apk, token, chat, caption)
    else:
        asyncio.run(mtproto(apk, token, chat, caption))
    print('Telegram mengonfirmasi ukuran APK.')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        sys.exit(f'Pengiriman gagal ({type(error).__name__}). Periksa konfigurasi bot dan izin chat.')
