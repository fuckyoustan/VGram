# Pemeriksaan Miuix Chat

## Tema dan percakapan

`./gradlew -p miuix-ui testDebugUnitTest assembleDebug` menguji prioritas warna, kontras pasangan teks pada aset siang/malam, dan kondisi judul. Ini pengujian pustaka. Pemeriksaan berikut masih membutuhkan APK dan perangkat.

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

Sampel host berfluktuasi. Belum ada pengukuran Android. Bandingkan `MessagesStorage.localSearch` dan waktu ketikan sampai hasil tampil di perangkat yang sama, masing-masing dengan 50, 200, 600 dialog dan jeda asli. Periksa hasil identik, kueri lama, akun berganti, transliterasi, emoji dan duplikat. Pertahankan default nonaktif hingga p95 lokal pada 600 membaik sedikitnya 10% tanpa regresi daftar kecil atau waktu total. Periksa APK uji memiliki `lib/<abi>/libmiuix_search.so` untuk empat ABI serta JNI termuat pada perangkat.

## Push dan akun

Jalankan dari akar repositori dengan JDK 21 dan Python 3:

```sh
python -m unittest discover -s tests
javac -d build/test TMessagesProj/src/main/java/org/telegram/messenger/PushHealth.java TMessagesProj/src/main/java/org/telegram/messenger/PushRegistration.java tests/PushHealthTest.java tests/PushRegistrationTest.java
java -ea -cp build/test PushHealthTest
java -ea -cp build/test org.telegram.messenger.PushRegistrationTest
cargo test --locked --manifest-path rust/Cargo.toml
```

Hasil lokal: pustaka UI debug dan tiga tes Kotlin lulus. Tes Rust dan JVM memeriksa pencocokan, hasil lama, fallback dan JNI. `llvm-nm` menemukan ekspor `LocalNameFilter_nativeMatch` untuk arm64-v8a, armeabi-v7a, x86 dan x86_64. Tes JVM `PushHealthTest` memeriksa status per akun, pergantian permintaan token dan izin. Pemeriksaan Python atas sumber mendeteksi pola log sensitif dan perubahan jalur listener. Pengujian tersebut belum membuktikan pengiriman dari server.

`PushHealth.INSTANCE` menyimpan status sementara selama proses berjalan. Periksa `available()`, `permitted()`, `token()`, `registration(account)` dan `lastPush(account)` di debugger. Izin diperbarui saat inisialisasi dan penerimaan pesan. `READY` berarti Firebase menyediakan token. `REGISTERED` berarti Telegram mengonfirmasi pendaftaran akun. `lastPush` berubah saat payload FCM dikenali untuk akun aktif, termasuk saat chat dibisukan. Jangan merekam token, isi pesan, identitas akun atau kunci di hasil pengujian.

`PushRegistrationTest` memeriksa keputusan pendaftaran saat token atau penyedia berubah, saat callback diulang, dan saat penyegaran berkala. `UserConfig` menyimpan pasangan token dan penyedia terakhir yang dikonfirmasi di preferensi privat tiap akun untuk pembatalan saat logout. `PushHealth` hanya melaporkan hasil upaya terakhir. Jika izin notifikasi diubah, status izin di debugger dapat tertinggal hingga pemeriksaan berikutnya.

**Rilis ditahan.** Konfigurasi pengembang untuk Telegram dan Firebase belum tersedia, ADB tidak mendeteksi perangkat. Periksa manifest gabungan, paket dan sumber daya Firebase setelah APK tersedia. Lakukan uji berikut menggunakan dua akun uji dengan persetujuan pemilik dan pengirim Telegram yang terverifikasi:

1. Kirim dari perangkat kedua saat aplikasi terbuka, di latar belakang dan setelah proses dihentikan sistem. Bedakan dari penghentian paksa oleh pengguna. Pastikan waktu push berubah dan hanya ada satu notifikasi sesuai preferensi, termasuk jika callback berulang.
2. Ketuk notifikasi untuk masing-masing akun dan periksa akun serta chat tujuan. Ulangi untuk chat yang dibisukan dan izin notifikasi yang ditolak. Hormati pengaturan channel Android.
3. Uji pembaruan token, logout ketika pendaftaran masih berjalan, lalu login dengan akun lain. Periksa status akun lama hilang, akun lain tetap aktif dan notifikasi lama berhenti.
4. Uji perangkat tanpa Play Services. Periksa aplikasi tetap dapat tersambung dan menyinkronkan pesan melalui mekanisme bawaan. Periksa log lokal tanpa menyalin payload atau token.
