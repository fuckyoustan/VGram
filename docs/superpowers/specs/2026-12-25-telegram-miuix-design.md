# Klien Telegram pihak ketiga untuk Android

25 Desember 2026 · Rancangan untuk ditinjau

Pengguna memilih Miuix + Rust dan meminta agar pekerjaan terbatas pada klien Telegram. Seluruh kode dan konfigurasi baru berada di `telegram-miuix/`. Keputusan lain di bawah ini adalah usulan teknis dan batas versi uji pertama.

## Hasil yang dituju

Pengguna Android yang sudah punya akun Telegram bisa masuk, membuka percakapan pribadi yang sudah ada, bertukar pesan teks, menutup aplikasi, lalu kembali tanpa meminta kode baru. Keberhasilan pengiriman berarti Telegram sudah mengonfirmasi pesan. Mengetuk tombol kirim saja belum cukup.

Versi uji internal mendukung satu akun, Pesan Tersimpan dan percakapan pribadi dengan pengguna lain. Grup, bot, channel, pembuatan akun, pencarian kontak, lampiran, panggilan, Secret Chat, notifikasi latar belakang dan arsip luring berada di luar tahap ini. Tampilkan penanda jenis konten untuk media yang tidak dapat dibuka. Jangan menyimpan atau menampilkan isi media sekali lihat. Chat biasa menggunakan perlindungan cloud Telegram. Jangan menjanjikan enkripsi ujung ke ujung.

## Pendekatan yang dipertimbangkan

| Pendekatan | Konsekuensi |
| --- | --- |
| **Miuix + Rust melalui JNI**, dipilih pengguna | Mempertahankan pustaka Rust dan pembagian kerja dengan Kotlin. Tim perlu menguji pemetaan data, siklus hidup JNI dan pengemasan pustaka native. |
| Miuix + TDLib | TDLib menangani lebih banyak sinkronisasi dan penyimpanan. Peran klien Rust yang sudah dirintis berubah. |
| Fork Telegram Android | Fitur awal paling lengkap, dengan biaya pemeliharaan fork, penyesuaian UI dan build submodul native. |

Usulan pustaka: `grammers-client` 0.12.0. API publiknya mencakup login pengguna bertahap, autentikasi dua langkah, dialog, riwayat, pengiriman dan pembaruan. `mtproto = "0.6"` di manifest awal tidak tersedia di crates.io. Ferogram juga menyediakan klien Rust, tetapi membawa modul kerangka kerja tambahan yang belum diperlukan. Gunakan implementasi protokol pustaka. Kunci versi dependensi dan uji lintas ABI sebelum memperluas UI.

## Alur pengguna

Nama kerja **Miuix Chat**. Pembuka menjelaskan bahwa ini klien pihak ketiga yang memakai API Telegram. Gunakan ikon sendiri, bahasa Indonesia dan tema sistem terang/gelap. Sketsa alur:

```text
Masuk                  Percakapan                  Rina
Nomor +kode negara     Pesan Tersimpan             Rina: Sudah sampai?
→ kode Telegram        Rina     Sudah sampai?      Saya: Sudah ✓
→ sandi jika diminta   ⋮ Keluar                    [Tulis pesan] [Kirim]
```

1. Periksa konfigurasi dan sesi saat aplikasi dibuka. Jika konfigurasi pengembang kosong, tampilkan petunjuk konfigurasi lokal. Jika jaringan gagal, sediakan coba lagi tanpa membuang sesi. Hanya sesi yang dinyatakan tidak sah oleh Telegram yang dikembalikan ke alur masuk secara otomatis.
2. Minta nomor internasional, lalu kode melalui metode yang dipilih Telegram. Jangan menjamin SMS. Jika akun memakai verifikasi dua langkah, minta sandi dengan masukan tersamarkan. Kode salah dapat diperbaiki, kode kedaluwarsa perlu permintaan baru. Hormati waktu tunggu Telegram. Jika Telegram meminta metode yang belum didukung, jelaskan batasnya dan izinkan kembali. Jangan meminta ulang kode secara otomatis.
3. Daftar menampilkan nama, cuplikan teks terakhir, waktu dan jumlah belum dibaca. Usulan untuk versi uji: hanya tampilkan folder utama Telegram. Kecualikan percakapan yang diarsipkan, termasuk cuplikan dan pembaruan, sampai Telegram memindahkannya kembali ke folder utama. Ambil dialog bertahap sampai satu halaman terisi atau sumber habis, meskipun ada halaman yang semuanya tersaring. Sediakan keadaan memuat, kosong, gagal dan muat ulang.
4. Usulan untuk status dibaca: buka pada pesan pertama yang belum dibaca, atau pesan terbaru jika semuanya sudah dibaca. Muat riwayat ke kedua arah dan pertahankan posisi saat menggulir. Telegram menandai semua pesan sampai ID yang dikirim. Selama percakapan terlihat dan aplikasi aktif, kirim batas baca hingga pesan masuk terakhir yang tampil. Jika pengguna sengaja melompat ke pesan terbaru, pesan sebelumnya ikut terbaca. Teruskan status mengetik serta status kehadiran sesuai privasi Telegram. Tampilkan perubahan dan penghapusan pesan dari server.
5. Abaikan draf kosong. Selama pengiriman berlangsung, tahan ketukan kedua. Pertahankan draf jika gagal. Jika hasil tidak pasti karena koneksi putus, muat ulang riwayat sebelum menawarkan pengiriman ulang manual. Bedakan pesan yang sudah diterima server dari pesan yang sudah dibaca lawan bicara.
6. Keluar memerlukan konfirmasi. Panggil `sign_out`, hentikan koneksi dan bersihkan data lokal setelah konfirmasi server atau sesi terbukti dicabut. Jika server tidak terjangkau, jelaskan bahwa sesi masih aktif dan tawarkan coba lagi. Menutup aplikasi mempertahankan sesi.

## Struktur dan batas tanggung jawab

- **`android/` di dalam `telegram-miuix/`**: proyek Gradle mandiri, `com.telegrammiuix`, usulan minimum Android 8 (API 26). `MainActivity` menjadi titik masuk. Gunakan Kotlin, Compose dan `top.yukonga.miuix.kmp:miuix-ui:0.9.4` untuk tema, bilah judul, kolom input, tombol dan dialog. ViewModel memegang keadaan layar melalui `StateFlow`. Gunakan label aksesibilitas, target sentuh sekurangnya 48 dp, dukungan skala teks dan insets keyboard. Tidak perlu menyalin modul Android lain.
- **`src/lib.rs` dan `src/app/`**: pertahankan nama `telegram_miuix_client` dan keluaran `cdylib` untuk JNI. Tambahkan `rlib` untuk pengujian Rust. Satu pemilik klien per proses mengelola runtime Tokio, tugas jaringan, sesi dan urutan perintah autentikasi. Hapus target CLI `src/main.rs` yang memanggil `App` yang belum ada dan deklarasi UI Rust kosong. Tempatkan UI sepenuhnya di Kotlin.
- **`src/telegram/`**: ganti `Client` simulasi dengan adaptor Grammers. Jalankan `SenderPool` dan periksa `is_authorized`. Gunakan `request_login_code`, `sign_in`, `check_password` dan `get_me` sesuai tahap. Simpan token login sementara di Rust. Setelah otorisasi, jalankan `iter_dialogs`, `iter_messages`, `send_message` dan `stream_updates`. Gunakan API bertipe dari pustaka untuk operasi yang belum punya fungsi tingkat tinggi. Simpan referensi peer di Rust. Gunakan kembali tipe yang relevan di `types.rs`, dengan identitas percakapan bertipe dan kunci pesan `(percakapan, id pesan)`. Data yang belum diketahui tetap opsional.
- **`src/ffi/`**: JNI menyediakan buka, perintah, ambil kejadian dengan batas waktu, dan tutup. Panggil dari coroutine di luar thread UI, dengan jalur terpisah untuk menerima kejadian agar perintah tetap berjalan. Gunakan JSON UTF-8 berversi untuk perintah dan respons, ID permintaan, ID sesi lokal serta kode galat yang aman ditampilkan. ID Telegram memakai bilangan bulat 64-bit di kedua sisi. Tolak perintah salah tahap, versi tak dikenal dan pegangan kedaluwarsa. Tangani kesalahan JNI tanpa panic melintasi batas bahasa.

Rotasi layar mempertahankan klien yang sama. Saat aplikasi kembali aktif, segarkan dialog dan percakapan terbuka, termasuk setelah celah pembaruan atau antrean penuh. Batasi antrean, gabungkan permintaan penyegaran dan abaikan respons dari sesi atau layar sebelumnya. Gabungkan pembaruan dengan hasil kirim berdasarkan kunci pesan. Saat masuk latar belakang, hentikan indikator mengetik, perbarui kehadiran dan hentikan pekerjaan aktif yang tidak diperlukan. Saat keluar, batalkan tugas dan kosongkan antrean sebelum membuka sesi lain.

## Identitas aplikasi dan perlindungan data

- Pengembang menyediakan `api_id` dan `api_hash` sendiri melalui properti Gradle lokal yang diabaikan Git atau variabel lingkungan. Build uji tanpa nilai ini harus tetap dapat berjalan hingga layar konfigurasi. Nilai dalam APK dapat diekstrak. Jangan memakai kredensial milik aplikasi resmi, meminta kredensial lewat percakapan pengembangan, atau mencetak nilai saat build.
- Gunakan `grammers-session` 0.12 dengan `serde` dan tanpa fitur SQLite bawaan. Adaptor `Session` menyimpan data pusat data dan otorisasi dalam format berversi; cache peer dan posisi pembaruan dapat dibangun kembali saat memulai proses melalui pemuatan dialog dan riwayat. Ini menghindari dependensi native `libsql` untuk versi awal.
- Penyimpanan privat Android menerima data sesi dalam byte melalui antarmuka JNI khusus, terpisah dari JSON layar. Enkripsi dengan AES-GCM melalui Android Keystore, gunakan IV baru tiap penulisan, dan ganti berkas di `noBackupFilesDir` secara atomik. Serialkan penulisan dan pastikan tersimpan sebelum menyatakan login selesai. Saat keluar hapus berkas serta kunci. Jika penyimpanan atau dekripsi gagal, tampilkan galat dengan pilihan coba lagi atau reset lokal setelah konfirmasi. Jelaskan bahwa reset lokal tidak mencabut sesi di server.
- Jangan menulis nomor, kode, sandi, isi pesan, token atau data sesi ke log, laporan crash maupun saved state. Hanya simpan draf dan pesan di memori. Hindari log mentah dari pustaka jaringan. Jangan menambahkan layanan perantara.

## Urutan pembuktian dan kriteria penerimaan

1. **Rust dan JNI:** verifikasi dependensi, uji mesin status login, kesalahan jaringan, pembatasan Telegram, penggabungan pembaruan, penyaringan dialog dan keluarnya akun dengan data uji lokal. JVM memanggil pustaka asli untuk memeriksa Unicode, JSON rusak, batas waktu, tutup berulang dan pembatalan. Tidak ada jalur produksi yang mengembalikan pengguna atau keberhasilan tiruan.
2. **Android:** bangun dengan `cargo-ndk` untuk `arm64-v8a`, `armeabi-v7a` dan `x86_64`. Pastikan APK memuat `libtelegram_miuix_client.so` untuk tiap ABI. Uji emulator mencakup pembukaan aplikasi, konfigurasi kosong, rotasi, penyimpanan terenkripsi, reset, tema dan kegagalan jaringan. Pisahkan pengujian otomatis tanpa akun dari verifikasi langsung.
3. **Uji dengan akun milik penguji:** gunakan kredensial aplikasi sendiri. Masuk dengan kode dan 2FA bila aktif, kirim teks unik ke Pesan Tersimpan, bandingkan dengan klien lain, lalu saksikan balasan dari klien lain tanpa memuat ulang manual. Paksa proses berhenti dan buka kembali. Periksa pemulihan sesi, pengiriman saat jaringan terputus dan keluar. Setelah keluar, pembukaan ulang harus meminta login. Kirim ke pengguna lain hanya atas tindakan penguji kepada peserta yang setuju.
4. **Sebelum distribusi:** tinjau kembali ketentuan Telegram, perilaku dasar, privasi, lisensi dan identitas aplikasi. Dukungan channel memerlukan dukungan pesan bersponsor resmi. Versi uji ini belum siap dipublikasikan.

Pelaksana dapat menentukan versi Gradle, AGP, SDK kompilasi dan Kotlin yang kompatibel, ukuran halaman, implementasi antrean, format biner sesi, rincian tampilan serta kerangka pengujian. Kompatibilitas semua ABI, pengiriman kode dan koneksi ke Telegram perlu dibuktikan lewat pengujian.

## Referensi

- [Ketentuan API Telegram](https://core.telegram.org/api/terms) dan [pendaftaran aplikasi](https://core.telegram.org/api/obtaining_api_id)
- [API Grammers 0.12](https://docs.rs/grammers-client/0.12.0/grammers_client/client/struct.Client.html) dan [antarmuka Session](https://docs.rs/grammers-session/0.12.0/grammers_session/trait.Session.html)
- [Miuix untuk Compose](https://github.com/compose-miuix-ui/miuix) dan [artefak Android 0.9.4](https://repo.maven.apache.org/maven2/top/yukonga/miuix/kmp/miuix-ui-android/0.9.4/)
