# VGram untuk Android

Klien tidak resmi yang menggunakan API Telegram. Fork ini mempertahankan login, penyimpanan akun, sinkronisasi, navigasi dan notifikasi Telegram Android. Antarmuka iOS menjadi tampilan bawaan VGram untuk daftar chat, percakapan, kolom tulis dan menu pesan. Penyaringan nama lewat Rust masih dalam pengujian dan nonaktif secara bawaan.

**Status: pengembangan.** Pengiriman FCM dari Telegram belum terverifikasi. Lihat [hasil pengujian dan syarat rilis](docs/verification.md).

## Build dan distribusi

Semua tes dan build dijalankan di [Actions > VGram Android](https://github.com/fuckyoustan/VGram/actions/workflows/apk.yml). Pilih **Run workflow** pada `main` untuk menjalankan salah satu jalur berikut. APK ditujukan untuk Android API 23 ke atas dengan prosesor ARM64.

| Pilihan | Pemicu otomatis | Aplikasi | Tujuan |
| --- | --- | --- | --- |
| `test` | Push ke `main` | VGram Beta (`com.vgram.app.beta`) | Pesan Telegram saja |
| `candidate` | Manual | VGram (`com.vgram.app`) bertanda tangan | Pesan pribadi penguji FCM |
| `release` | Tag `v` diikuti `APP_VERSION_NAME` | VGram (`com.vgram.app`) | Telegram dan GitHub Releases beserta SHA-256 |

Pull request hanya menjalankan pemeriksaan kode. Workflow tidak menyimpan APK sebagai artefak Actions. Riwayat eksekusi tetap tersedia. Kedua aplikasi dapat dipasang berdampingan. Pembaruan Beta memerlukan sertifikat yang sama dengan aplikasi terpasang.

## Konfigurasi GitHub Actions

Tambahkan nilai berikut di **Settings > Secrets and variables > Actions > Secrets** pada repositori VGram. Jangan menaruh nilainya di kode atau log.

| Secret | Isi |
| --- | --- |
| `TG_API_ID`, `TG_API_HASH` | [Kredensial aplikasi Telegram](https://core.telegram.org/api/obtaining_api_id) milik pengembang VGram. |
| `GOOGLE_SERVICES_JSON` | Isi JSON klien Android dari [Firebase](https://console.firebase.google.com/) dengan kedua nama paket di atas. Jangan gunakan akun layanan atau kunci server. |
| `TELEGRAM_BOT_TOKEN` | Token bot distribusi dari BotFather. |
| `TELEGRAM_CHAT_ID` | ID chat numerik atau `@username` channel. Mulai percakapan dengan bot atau beri bot izin mengirim dokumen di grup atau channel tujuan. |
| `TELEGRAM_TEST_CHAT_ID` | Khusus `candidate`: ID positif chat pribadi penguji, berbeda dari tujuan utama. Penguji perlu menghubungi bot terlebih dahulu. |
| `MAPS_API_KEY` | Opsional untuk Google Maps. Batasi penggunaannya sesuai paket dan sertifikat. |

Bot API mengirim dokumen sampai 50.000.000 byte. Untuk APK lebih besar, Telethon memakai MTProto dengan bot yang sama, API ID dan hash aplikasi, serta sesi di memori runner. Pesan menyertakan jenis build, nomor run, cabang atau tag, commit dan SHA-256. Nilai klien Telegram dan Firebase yang dikemas ke APK dapat diekstrak. Batasi penerima build uji.

## Pembaruan Beta

Gunakan satu keystore PKCS#12 khusus VGram Beta. Simpan Base64 keystore di `NIGHTLY_KEYSTORE_BASE64`, alias di `NIGHTLY_KEY_ALIAS` dan kata sandi di `NIGHTLY_STORE_PASSWORD` serta `NIGHTLY_KEY_PASSWORD`. Isi **Variables > `EXPECTED_NIGHTLY_SIGNER_SHA256`** dengan sidik jari SHA-256 sertifikat (64 digit heksadesimal tanpa titik dua). Cadangkan keystore terenkripsi dan simpan kata sandi secara terpisah. Jika konfigurasi hilang, pulihkan kunci yang sama dan cocokkan sidik jari dengan catatan semula.

Setiap run `test` memakai `versionCode = 74219 + 10 × GITHUB_RUN_NUMBER`. Percobaan ulang mempertahankan versi. Pertahankan urutan nomor workflow dan gunakan APK dari run terbaru. Distribusi berhenti bila kunci, versi, atau paket tidak cocok.

Beta lama memakai kunci sementara. Jika Android menolak pembaruan karena sertifikat berbeda dan kunci lama tidak tersedia, penggantian sekali diperlukan. Pastikan akses masuk dan simpan data penting sebelum menghapus aplikasi. Secret Chat serta data lokal bisa hilang saat aplikasi dihapus.

## Rilis

Tambahkan secret `RELEASE_KEYSTORE_BASE64` (keystore dalam Base64), `RELEASE_STORE_PASSWORD`, `RELEASE_KEY_ALIAS`, dan `RELEASE_KEY_PASSWORD`. Simpan salinan kunci di tempat aman untuk pembaruan. Jalankan `candidate` dari `main` dan periksa [pengiriman FCM dari Telegram](https://core.telegram.org/api/push-updates) pada paket stabil di perangkat. Setelah terverifikasi, isi **Variables > `FCM_VERIFIED_SHA`** dengan SHA commit lengkap yang diuji. Rilis membangun ulang commit tersebut. Ulangi verifikasi bila konfigurasi push berubah.

Naikkan `APP_VERSION_NAME` dan `APP_VERSION_CODE` di `gradle.properties` untuk setiap versi baru. Pilih `release` pada `main` atau dorong tag yang sesuai, misalnya `v13.4.6` untuk `13.4.6`. Gunakan satu pemicu per versi. Workflow memeriksa paket, label, ABI dan tanda tangan sebelum pengiriman. Publikasi GitHub berjalan setelah Telegram mengonfirmasi ukuran dokumen.

## Sumber dan lisensi

- [Telegram Android 13.4.6](https://github.com/TelegramMessenger/Telegram-Android/tree/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7), Nikolai Kudashov dan kontributor, [GNU GPL](LICENSE). Pertahankan atribusi dan sediakan kode sumber lengkap yang sesuai dengan setiap APK yang dibagikan, termasuk perubahan fork dan instruksi build.
- [entinyGram Android](https://github.com/entinyGram/android/tree/a9b63e1a304b8b0fa27b47336cd738a74018672b) menjadi acuan komponen iOS yang diadaptasi ke View Telegram. Pemberitahuan dan lisensi adaptasi tercatat di [third_party/entinygram/LICENSE](third_party/entinygram/LICENSE).
- [tgclient](https://github.com/dikafarabian/tgclient/tree/2a72b0f27ccdc0da0f8e14df9f3bd5035db54cfe) menjadi acuan konfigurasi dan diagnostik FCM. Tampilan pesan dan navigasi yang tidak memiliki padanan iOS aktif tetap menggunakan View native Telegram.
- Sebelum distribusi, periksa [ketentuan API Telegram](https://core.telegram.org/api/terms) dan [panduan keamanan](https://core.telegram.org/mtproto/security_guidelines).
