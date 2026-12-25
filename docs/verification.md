# Pemeriksaan VGram

## Beranda Chat Miuix

`HomeLayoutTest` mencakup preferensi kosong atau rusak, lebar 320 dan 600 dp, inset 0 dan 24 dp, tab opsional, batas kelompok dan progres gulir. `test_home.py` memeriksa label bawaan dan Indonesia serta pemakaian kebijakan kelompok dan gulir oleh host Java. Keduanya berjalan di GitHub Actions. Pemeriksaan kode dan kompilasi belum membuktikan tampilan pada perangkat.

| Pemeriksaan perangkat yang masih diperlukan | Hasil yang diharapkan |
| --- | --- |
| Pengaturan Chat, Daftar Chat, Gaya navigasi | Tetap saat instalasi baru. Mengambang berlaku saat kembali. Tab dan posisi gulir tetap sama. Pilihan bertahan setelah mulai ulang dan ganti akun. |
| Berita aktif atau nonaktif, Panggilan aktif atau nonaktif, akun berbeda | Ketuk, tekan lama, ketuk ulang dan geser membuka tujuan yang sesuai. Avatar dan lencana mengikuti akun. |
| Tanpa sematan, semua disematkan, campuran, sematan berbeda per folder | Satu judul per kelompok berisi chat. Seret, lepas sematan dan arsipkan tanpa memindahkan baris layanan ke kelompok. |
| Stories terbuka, tertutup, milik sendiri atau kosong | Satu judul saat menggulir. Aksi status, koneksi, pencarian, tulis dan pilih banyak tetap tersedia pada mode yang sesuai. |
| Kedua gaya navigasi, gestur dan tiga tombol, layar 320 dp hingga tablet | Chat terakhir dan tombol tulis dapat dijangkau, termasuk saat pembaruan aplikasi tersedia. |

Judul besar menunjukkan halaman aktif dan mengecil agar ada ruang saat membaca. Jarak antarbagian memisahkan sematan tanpa menambah indeks chat. Permukaan terang atau gelap mengikuti tema pengguna. Garis bawah menunjukkan folder aktif. Bayangan tipis hanya membedakan bilah mengambang dari konten di bawahnya.

## Tema dan percakapan

Job `verify` di [GitHub Actions](../.github/workflows/apk.yml) menguji prioritas warna, kontras pasangan teks pada aset siang/malam, dan kondisi judul. Pemeriksaan berikut masih membutuhkan APK dan perangkat.

- Instal baru dan buka kembali setelah memilih tema lain. Uji mode terang, gelap, otomatis, tema per chat dan pratinjau yang dibatalkan. Bandingkan warna, wallpaper dan ukuran teks sebelum dan sesudah batal.
- Gunakan akun biasa dan Premium, dengan dan tanpa stories. Periksa satu judul saja saat berpindah tab, akun, arsip, status koneksi, seleksi, pencarian dan rotasi. Ketuk judul, cari, tulis, dan buka status emoji.
- Di ponsel kecil (375 dp), besar dan tablet, periksa potret/lanskap, bahasa Indonesia dan RTL, TalkBack, keyboard fisik, teks 200%, animasi mati, sasaran 48 dp, inset dan posisi keyboard. Periksa juga daftar kosong, pemuatan dan jaringan putus.
- Geser, balas, pilih pesan, kirim ke Pesan Tersimpan, buka kembali, gunakan lampiran, rekam dan buka emoji. Periksa waktu dan centang pada wallpaper kustom.
- Bandingkan dua instalasi bersih dengan `-PMIUIX_UI=false` dan `true`, data serta perangkat sama, tanpa debugger. Catat waktu mulai, memori, p95 frame dan proporsi frame lambat saat gulir dan membuka chat. Selidiki kenaikan p95 di atas 5% atau frame lambat di atas satu poin persentase.

Permukaan netral membedakan daftar dan percakapan. Biru menandai tindakan utama dan pesan belum dibaca. Judul Miuix mengikuti skala teks sistem; jarak avatar dan teks memisahkan pengirim dari pratinjau. Baris Telegram mempertahankan posisi gestur dan daur ulang. Gelembung membedakan arah pesan lewat posisi dan warna. Transisi mengikuti kontrol Telegram yang sudah ada.

## Percobaan pencarian nama

`-PMIUIX_RUST_SEARCH=true` mengaktifkan prafilter grup dan channel dari antrean penyimpanan. Tanpa opsi ini, aplikasi memakai pencarian Telegram dan tidak membutuhkan Rust. Tidak ada cache nama. Pencarian pengguna, username, kontak, pesan dan server tetap di Telegram. Jika JNI gagal atau menolak kandidat yang cocok menurut Java, seluruh kandidat diteruskan ke Telegram. Pemeriksaan ulang serta pembacaan nama tambahan punya biaya.

Sampel pertama Windows, JDK 21, Rust release, `LocalNameFilterTest`, 50 pemanasan dan 100 putaran, tanpa `-Xcheck:jni`. Waktu p95 dalam mikrodetik, hanya pemanggilan filter dengan masukan sintetis:

| Nama | Java | JNI termasuk salinan |
| ---: | ---: | ---: |
| 50 | 151,8 | 257,7 |
| 200 | 1264,1 | 7778,9 |
| 600 | 100,4 | 2591,9 |

Sampel host berfluktuasi. Belum ada pengukuran Android. Bandingkan `MessagesStorage.localSearch` dan waktu ketikan sampai hasil tampil di perangkat yang sama, masing-masing dengan 50, 200, 600 dialog dan jeda asli. Periksa hasil identik, kueri lama, akun berganti, transliterasi, emoji dan duplikat. Pertahankan default nonaktif hingga p95 lokal pada 600 membaik sedikitnya 10% tanpa regresi daftar kecil atau waktu total. APK CI reguler hanya menargetkan ARM64 dan tidak mengaktifkan Rust.

## Push dan akun

Lihat hasil per commit di GitHub Actions. Tes Rust dan JVM memeriksa pencocokan, hasil lama, fallback dan JNI. Tes JVM `PushHealthTest` memeriksa status per akun, pergantian permintaan token dan izin. Pemeriksaan Python atas sumber mendeteksi pola log sensitif dan perubahan jalur listener. Pengiriman APK oleh bot distribusi tidak membuktikan pengiriman FCM dari server Telegram.

`PushHealth.INSTANCE` menyimpan status sementara selama proses berjalan. Periksa `available()`, `permitted()`, `token()`, `registration(account)` dan `lastPush(account)` di debugger. Izin diperbarui saat inisialisasi dan penerimaan pesan. `READY` berarti Firebase menyediakan token. `REGISTERED` berarti Telegram mengonfirmasi pendaftaran akun. `lastPush` berubah saat payload FCM dikenali untuk akun aktif, termasuk saat chat dibisukan. Jangan merekam token, isi pesan, identitas akun atau kunci di hasil pengujian.

`PushRegistrationTest` memeriksa keputusan pendaftaran saat token atau penyedia berubah, saat callback diulang, dan saat penyegaran berkala. `UserConfig` menyimpan pasangan token dan penyedia terakhir yang dikonfirmasi di preferensi privat tiap akun untuk pembatalan saat logout. `PushHealth` hanya melaporkan hasil upaya terakhir. Jika izin notifikasi diubah, status izin di debugger dapat tertinggal hingga pemeriksaan berikutnya.

**Rilis ditahan.** Konfigurasi pengembang untuk Telegram dan Firebase belum tersedia, ADB tidak mendeteksi perangkat. Periksa manifest gabungan, paket dan sumber daya Firebase setelah APK tersedia. Lakukan uji berikut menggunakan dua akun uji dengan persetujuan pemilik dan pengirim Telegram yang terverifikasi:

1. Kirim dari perangkat kedua saat aplikasi terbuka, di latar belakang dan setelah proses dihentikan sistem. Bedakan dari penghentian paksa oleh pengguna. Pastikan waktu push berubah dan hanya ada satu notifikasi sesuai preferensi, termasuk jika callback berulang.
2. Ketuk notifikasi untuk masing-masing akun dan periksa akun serta chat tujuan. Ulangi untuk chat yang dibisukan dan izin notifikasi yang ditolak. Hormati pengaturan channel Android.
3. Uji pembaruan token, logout ketika pendaftaran masih berjalan, lalu login dengan akun lain. Periksa status akun lama hilang, akun lain tetap aktif dan notifikasi lama berhenti.
4. Uji perangkat tanpa Play Services. Periksa aplikasi tetap dapat tersambung dan menyinkronkan pesan melalui mekanisme bawaan. Periksa log lokal tanpa menyalin payload atau token.
