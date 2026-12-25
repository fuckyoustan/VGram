# Miuix Chat untuk Android

Klien tidak resmi yang menggunakan API Telegram. Fork ini mempertahankan login, penyimpanan akun, sinkronisasi, navigasi dan notifikasi Telegram Android. Tema Miuix mencakup daftar chat dan percakapan. Penyaringan nama lewat Rust masih dalam pengujian dan nonaktif secara bawaan.

**Status: pengembangan.** Pengiriman FCM dari Telegram belum terverifikasi. Lihat [hasil pengujian dan syarat rilis](docs/verification.md).

## Menyiapkan build

1. Jalankan `git submodule update --init --recursive --depth 1` dari akar fork. Pada Windows, aktifkan jalur panjang Git untuk checkout ini bila diperlukan. Gunakan JDK 21, Android SDK 36, Build Tools 36.0.0, NDK 27.2.12479018 dan CMake 3.22.1. Minimum Android API 23.
2. Untuk menguji tema tanpa akun atau Firebase, jalankan `./gradlew -p miuix-ui testDebugUnitTest assembleDebug`. Modul mandiri memakai AGP 9.1.1. Proyek Telegram memakai AGP 9.5.2. Di PowerShell tanpa `gradlew.bat`, jalankan `java -cp gradle/wrapper/gradle-wrapper.jar org.gradle.wrapper.GradleWrapperMain` dengan argumen yang sama.
3. Dapatkan [API ID dan hash aplikasi sendiri](https://core.telegram.org/api/obtaining_api_id). Isi `TG_API_ID` dan `TG_API_HASH` di `~/.gradle/gradle.properties` pribadi. `MAPS_API_KEY` diperlukan untuk integrasi Google Maps. Nilai klien yang dikemas dalam APK bisa diekstrak.
4. Daftarkan `com.telegrammiuix.beta` dan `com.telegrammiuix` di [Firebase](https://console.firebase.google.com/). Tempatkan konfigurasi klien di `TMessagesProj_App/google-services.json`. Periksa dengan `python Tools/firebase_config.py com.telegrammiuix.beta`. Jangan gunakan kunci server atau berkas akun layanan. Pastikan pengirim di sisi Telegram dapat mengirim ke proyek Firebase ini sesuai [dokumentasi push](https://core.telegram.org/api/push-updates).
5. Jalankan `./gradlew :TMessagesProj_App:assembleAfatDebug`. Workflow manual `apk.yml` membaca rahasia CI `TG_API_ID`, `TG_API_HASH`, `GOOGLE_SERVICES_JSON`. Untuk build rilis, gunakan properti privat `RELEASE_STORE_FILE` (jalur absolut), `RELEASE_STORE_PASSWORD`, `RELEASE_KEY_ALIAS`, dan `RELEASE_KEY_PASSWORD` milik pengembang.

Untuk menguji Rust, pasang `cargo-ndk` 4.1.2 dan target `aarch64-linux-android`, `armv7-linux-androideabi`, `i686-linux-android`, `x86_64-linux-android`. Atur `ANDROID_NDK_HOME` lalu tambahkan `-PMIUIX_RUST_SEARCH=true` pada perintah build. Gunakan `-PMIUIX_UI=false` pada instalasi bersih untuk pembanding tampilan.

## Sumber dan lisensi

- [Telegram Android 13.4.6](https://github.com/TelegramMessenger/Telegram-Android/tree/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7), Nikolai Kudashov dan kontributor, [GNU GPL](LICENSE). Pertahankan atribusi dan sediakan kode sumber lengkap yang sesuai dengan setiap APK yang dibagikan, termasuk perubahan fork dan instruksi build.
- [Miuix Compose 0.8.7](https://github.com/compose-miuix-ui/miuix/tree/v0.8.7) dipilih untuk dukungan SDK 23/36. Pertahankan pemberitahuan lisensi Miuix dan dependensi lain saat distribusi.
- [tgclient](https://github.com/dikafarabian/tgclient/tree/2a72b0f27ccdc0da0f8e14df9f3bd5035db54cfe) menjadi acuan konfigurasi dan diagnostik FCM. [entinyGram](https://github.com/entinyGram/android) menjadi referensi fitur lanjutan. Tampilan mengacu pada Miuix.
- Sebelum distribusi, periksa [ketentuan API Telegram](https://core.telegram.org/api/terms) dan [panduan keamanan](https://core.telegram.org/mtproto/security_guidelines).
