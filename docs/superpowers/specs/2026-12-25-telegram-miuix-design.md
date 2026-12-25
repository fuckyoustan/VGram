# Miuix Chat: fork Telegram Android dengan Miuix, Rust dan FCM

25 Desember 2026 · Rancangan fork disetujui; referensi FCM diperbarui atas arahan pengguna. Menggantikan rancangan klien Grammers di `a432feb`.

Pengguna memilih fork langsung Telegram Android, Miuix sebagai satu-satunya acuan tampilan baru, Rust untuk pekerjaan lokal yang memengaruhi kelancaran, dan Firebase Cloud Messaging (FCM) mengacu pada **dikafarabian/tgclient**. Fitur tambahan entinyGram akan dipilih setelah tema berjalan. Nama kerja aplikasi adalah **Miuix Chat**.

## Pendekatan dan sumber

| Pendekatan | Dampak |
| --- | --- |
| **Fork langsung**, pilihan pengguna | Pertahankan mesin dan alur Telegram. Ubah sumber Android langsung dalam satu riwayat Git. Saat memperbarui versi resmi, tinjau konflik pada kelas UI yang diubah. |
| Kumpulan patch seperti entinyGram | Perbedaan dari sumber resmi lebih mudah dipisahkan, tetapi build membutuhkan proses penerapan dan pengujian patch tambahan. |
| Klien Grammers mandiri, rancangan awal | Perlu membangun ulang sinkronisasi, notifikasi, autentikasi dan banyak fitur. Menjalankannya bersamaan dengan klien resmi akan menggandakan pengelolaan sesi. |

- **Basis:** [Telegram Android 13.4.6 (7421)](https://github.com/TelegramMessenger/Telegram-Android/tree/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7). Ambil commit tersebut dari checkout bersih `../Telegram-Android/` ke `telegram-miuix/` sebagai riwayat upstream. Gabungkan riwayat dokumen lokal, pertahankan `.gitmodules` dan jalur modul resmi di akar. Biarkan checkout referensi utuh. Selamatkan kerangka Rust lokal yang belum terlacak sebelum integrasi, termasuk `.gitignore` yang bertabrakan; kembangkan ulang crate di `rust/`. Arsipkan simulasi dan tiga contoh konfigurasi Android di luar jalur build. Tidak perlu membuat fork publik atau melakukan push.
- **Tampilan:** [Miuix Compose v0.9.4](https://github.com/compose-miuix-ui/miuix/tree/v0.9.4), artefak `top.yukonga.miuix.kmp:miuix-ui:0.9.4`. Ikuti komponen, tipografi, warna, bentuk, jarak, interaksi dan transisi Miuix. Jangan menyalin UI entinyGram.
- **FCM:** [dikafarabian/tgclient](https://github.com/dikafarabian/tgclient/tree/2a72b0f27ccdc0da0f8e14df9f3bd5035db54cfe) pada cabang `base-luminegram`. Ikuti [alur build](https://github.com/dikafarabian/tgclient/blob/2a72b0f27ccdc0da0f8e14df9f3bd5035db54cfe/.github/workflows/apk.yml) serta perilaku FCM pada [PushConfig, PushStatus dan LuminePushLog](https://github.com/dikafarabian/tgclient/tree/2a72b0f27ccdc0da0f8e14df9f3bd5035db54cfe/TMessagesProj/src/main/java/app/lumine/push). Gunakan identitas dan konfigurasi Firebase aplikasi sendiri.
- **Fitur tambahan:** [entinyGram](https://github.com/entinyGram/android/tree/9e99476d56879856e3f2d533339d40888ec1083c) menjadi acuan setelah tema berjalan, misalnya filter belum dibaca dan terjemahan luring. Pertahankan privasi, batas akses, penghapusan pesan, status dibaca, serta pesan bersponsor sesuai [ketentuan Telegram](https://core.telegram.org/api/terms). Jangan mengimpor kumpulan patch atau sistem plugin secara menyeluruh.

## Versi uji pertama: tema yang dapat dipakai

Pertahankan seluruh alur bawaan: login, multiakun, percakapan pribadi dan grup, channel, arsip, media, panggilan, pencarian, pengaturan, serta pembukaan chat dari notifikasi. Fitur lama tetap dapat dipakai ketika migrasi visual berlangsung. Gunakan lokalisasi Telegram, termasuk Indonesia, arah RTL dan tema terang/gelap. Sketsa berikut menunjukkan elemen yang berubah, tanpa mengubah urutan tab dan folder pengguna.

```text
Daftar chat                            Percakapan
Chat                   Cari  Tulis     Kembali   Rina          Panggil  ⋮
Semua   Pribadi   Kerja                sedang mengetik…
Rina      Sudah sampai?   10.26   2    Sudah sampai?           10.26
Tim       Foto            10.21                   Sudah        10.27 ✓✓
Tab Telegram sesuai pengaturan         Lampiran   Tulis pesan   Mikrofon
```

1. **Tema dan daftar chat dulu.** Daftarkan pasangan tema Miuix siang/malam sebagai bawaan instalasi baru. Hormati pilihan tema lama, tema per chat, pratinjau dan penggantian tema saat berjalan. Gunakan warna dan tipografi `MiuixTheme` untuk header Compose pada daftar chat utama. Samakan warna permukaan, judul, ikon, tab, lencana, baris, tombol dan pemisah pada View Telegram melalui pemetaan ke `Theme.java` dan gaya gambar yang sesuai. Ukur warna teks dan latar, termasuk saat gelap. Perubahan harus terlihat pada komponen nyata di aplikasi.
2. **Percakapan.** Sesuaikan header, bentuk dan warna gelembung, waktu, centang, kolom tulis dan aksi dengan gaya yang sama. Pertahankan pemilihan pesan, balasan, gesture, perekaman, emoji, akses lampiran dan keyboard. Periksa kontras pada wallpaper serta tema pribadi. Layar lain mewarisi warna yang dapat dipetakan dan dimigrasikan bertahap.
3. **Kelancaran.** Pertahankan daur ulang `DialogCell`, `ChatMessageCell` dan animator Telegram. Hindari satu komposisi Compose per baris, pengiriman objek Telegram lengkap ke JNI dan akses disk pada thread UI. Dukung ukuran teks besar, TalkBack, target sentuh 48 dp dan preferensi animasi pengguna.

Saat pengguna mengganti tema, pertahankan tata letak, tipografi, bentuk dan interaksi Miuix. Ambil warna aktif dari Telegram dengan prioritas tema per chat, tema global pilihan pengguna, lalu palet Miuix untuk nilai yang belum tersedia. Pertahankan wallpaper dan pilihan ukuran teks. Gunakan sumber warna yang sama untuk Compose dan View agar pratinjau dan pembatalannya konsisten.

## Hubungan modul

`TMessagesProj_App` menjadi aplikasi utama. `TMessagesProj` tetap memiliki `MessagesController`, `ConnectionsManager`, penyimpanan, autentikasi, MTProto, `NotificationCenter`, FCM dan navigasi. Semua tindakan menggunakan akun aktif dan delegasi resmi. Tidak ada sesi atau penyimpanan kredensial Telegram kedua.

Tambahkan modul Android `:miuix-ui` berisi Kotlin, Compose, Miuix dan antarmuka sederhana yang bisa dipanggil Java. `TMessagesProj` menggunakan modul ini. Kirim keadaan UI ringkas dan callback dari host; modul UI tidak bergantung balik pada Telegram. Selaraskan versi plugin Compose dengan Kotlin yang dipakai build. Upstream mendeklarasikan Kotlin 2.2.10, sedangkan Miuix v0.9.4 dibangun dengan 2.4.20. Verifikasi kompatibilitas metadata, AGP, Compose dan minimum SDK dengan build kecil lebih dulu. Jika perlu, pilih rilis Miuix kompatibel dan dokumentasikan versinya. Jangan menaikkan minimum SDK atau membuang ABI diam-diam.

Untuk daftar utama, hubungkan `ComposeView` ke host `DialogsActivity` dan koordinasikan tab di `MainTabsActivity`. Ambil lifecycle dan saved state dari `LaunchActivity` melalui pohon View. Lepas komposisi dan observer ketika host dibuang atau diganti. Gunakan kembali aksi pencarian dan penulisan. Selama pencarian, seleksi, mode pemilih, atau transisi khusus, serahkan kontrol ke toolbar bawaan dan sembunyikan header Miuix agar tidak bertumpuk. Periksa kembali posisi inset, stories dan folder. `DialogsAdapter` serta `ChatActivity` tetap menjadi pemilik daftar dan interaksi. Buat sakelar build internal untuk membandingkan tampilan dengan upstream pada data dan perangkat yang sama.

## Rust dan bukti performa

Gunakan `cdylib` Rust melalui JNI untuk percobaan pertama: menyaring kandidat **nama dialog lokal** pada pencarian chat. Pertahankan hasil kontak, pesan, pencarian server, urutan dan aturan transliterasi resmi. Kirim hanya ID dan bentuk nama yang diperlukan, per batch, dari pekerja latar belakang. Rust tidak menerima isi pesan, token FCM atau materi sesi. Batasi cache per akun di memori, perbarui saat nama atau dialog berubah dan hapus saat keluar. Abaikan respons pencarian lama setelah kueri atau akun berubah. Jalur lama tetap tersedia jika pustaka tidak termuat, data belum siap atau hasil berbeda.

Bandingkan `MessagesStorage.localSearch()` dengan dan tanpa Rust pada perangkat yang sama. Gunakan 50, 200 dan 600 dialog sesuai batas kueri upstream, termasuk Unicode, transliterasi, emoji, kueri kosong dan nama duplikat. Ukur p95 mulai dari pemanggilan pencarian lokal hingga hasil siap, termasuk pembacaan data dan biaya JNI. Catat pula waktu total dari ketikan sampai hasil tampil, dengan jeda bawaan `DialogsSearchAdapter` tetap sama. Usulan aktivasi default: hasil identik, p95 pencarian lokal membaik setidaknya 10% pada 600 dialog dalam pengujian berulang, dan tidak terjadi regresi bermakna pada daftar kecil atau waktu total. Jika tidak, pertahankan Rust di build pengujian dan catat hasilnya.

Uji gulir dan pembukaan chat terpisah dari pencarian. Bandingkan frame lambat, p95 waktu frame, memori dan waktu mulai dengan build setara tanpa debugger. Selidiki regresi p95 di atas 5% atau kenaikan proporsi frame lambat di atas satu poin persentase sebelum rilis.

## FCM dan identitas aplikasi

- Usulan paket rilis `com.telegrammiuix`, debug `com.telegrammiuix.beta` mengikuti suffix upstream. Pertahankan namespace internal Java Telegram. Gunakan ikon sendiri, jelaskan pemakaian API Telegram dan status klien tidak resmi. Gunakan [API ID dan hash milik pengembang](https://core.telegram.org/api/obtaining_api_id), penandatanganan sendiri serta proyek Firebase untuk kedua paket. Periksa identitas akhir dalam manifest gabungan.
- Ikuti tgclient: terapkan plugin Google Services hanya di `TMessagesProj_App` untuk target ini. Hapus penerapan plugin dari pustaka `TMessagesProj`, pertahankan dependensi `firebase-messaging` di sana. Pasok `GOOGLE_SERVICES_JSON` dari rahasia CI ke `TMessagesProj_App/google-services.json` dan hapus file buatan CI walau build gagal. Dukung file lokal privat di jalur yang sama; jangan menimpa atau menghapus milik pengguna. Periksa paket sesuai varian. Cegah nilai contoh dan keystore contoh dipakai untuk distribusi. Kredensial server Firebase tidak boleh masuk APK. Konfigurasi klien di dalam APK dapat diekstrak.
- Gunakan jalur `FirebaseMessaging` → `PushListenerController` → `MessagesController.registerForPush` dan `GcmPushListenerService` bawaan untuk payload serta pembaruan token. Pertahankan pemetaan notifikasi, akun, deep link, izin Android 13+, channel dan preferensi bisu bawaan. Hindari listener kedua. FCM adalah prioritas untuk perangkat dengan Google Play Services. Pertahankan perilaku resmi saat layanan tidak tersedia. UnifiedPush berada di luar tahap ini.
- Jadikan FCM pilihan awal. Adaptasi diagnostik tgclient: bedakan ketersediaan layanan, izin sistem, permintaan token, hasil pendaftaran per akun dan waktu push terakhir, tanpa menyimpan token, isi push atau teks kesalahan sensitif dalam diagnostik. Abaikan callback FCM bila penyedia aktif bukan Google. Pemilih layanan, dukungan khusus MicroG, dan tampilan tgclient di luar cakupan.
- Uji tema secara lokal di modul UI dengan data sintetis yang terisolasi tanpa kredensial produksi. Build yang ditujukan untuk login dan push harus gagal dengan petunjuk jelas jika konfigurasi wajib hilang. Keluarkan berkas contoh Firebase kedua modul dari indeks Git fork sebelum menulis konfigurasi lokal ke jalur yang diabaikan Git. Hapus pencatatan payload dan token bawaan di `GcmPushListenerService`.
- Periksa sejak awal apakah pengembang dapat mengatur pengiriman di sisi Telegram sesuai [dokumentasi push](https://core.telegram.org/api/push-updates). Jika belum tersedia, lanjutkan pengembangan tema dan uji lokal. Tahan rilis sampai pesan Telegram sungguhan diterima melalui FCM. Token Firebase yang terbit saja belum membuktikan pengiriman.

## Urutan verifikasi dan batas rilis

1. Periksa 28 submodul yang belum diinisialisasi, termasuk build Media3, lalu siapkan submodul rekursif. Acuan awal: SDK 36, Build Tools 36.0.0, minSdk 23, NDK 27.2.12479018, CMake 3.22.1. Validasi varian `:TMessagesProj_App:assembleAfatDebug` dan modul UI. Uji Rust host dan JNI, kemas pustaka untuk `arm64-v8a`, `armeabi-v7a`, `x86`, `x86_64` via `cargo-ndk`. Verifikasi isi APK dan pemuatan pustaka saat runtime.
2. Uji daftar chat dan percakapan dalam terang/gelap, bahasa Indonesia dan RTL. Cek perubahan tema tanpa restart, rotasi, pergantian akun, pencarian, tab, swipe, balas, kirim teks ke Pesan Tersimpan, buka kembali sesi, serta pastikan header tidak rangkap. Uji kemungkinan regresi saat memakai tema lama dan mode seleksi.
3. Dengan konfigurasi sendiri dan perangkat Google Play, uji pesan dari akun peserta yang setuju ketika aplikasi di depan, di latar belakang dan sesudah proses dihentikan sistem. Pastikan jalur FCM benar-benar terpanggil, satu notifikasi sesuai pengaturan, ketuk membuka akun dan chat yang benar, token baru didaftarkan, logout menghentikan notifikasi akun lama. Periksa izin ditolak, chat dibisukan dan perangkat tanpa Google Play. Bedakan penghentian proses oleh sistem dari force-stop pengguna. Jangan mencetak payload atau token sebagai bukti.
4. Laporkan hasil build, regresi, benchmark dan uji langsung secara terpisah. Tanpa konfigurasi atau perangkat, tandai bagian yang belum dapat dibuktikan. Sebelum distribusi penuhi lisensi Telegram GPL, pemberitahuan lisensi Miuix dan komponen lain, ketersediaan sumber yang sesuai serta aturan merek Telegram. Rilis publik dan pengambilan fitur tambahan belum termasuk.

Pelaksana menentukan struktur internal modul, alat ukur, versi toolchain yang sesuai, rincian pemetaan warna, dan mekanisme pengiriman konfigurasi lokal setelah verifikasi build. Tinjau perubahan ruang lingkup yang memengaruhi kompatibilitas perangkat atau perilaku Telegram bersama pengguna.
