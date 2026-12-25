# Pemeriksaan Miuix Chat

## Tema dan percakapan

`./gradlew -p miuix-ui testDebugUnitTest assembleDebug` menguji prioritas warna, kontras pasangan teks pada aset siang/malam, dan kondisi judul. Ini pengujian pustaka. Pemeriksaan berikut masih membutuhkan APK dan perangkat.

- Instal baru dan buka kembali setelah memilih tema lain. Uji mode terang, gelap, otomatis, tema per chat dan pratinjau yang dibatalkan. Bandingkan warna, wallpaper dan ukuran teks sebelum dan sesudah batal.
- Gunakan akun biasa dan Premium, dengan dan tanpa stories. Periksa satu judul saja saat berpindah tab, akun, arsip, status koneksi, seleksi, pencarian dan rotasi. Ketuk judul, cari, tulis, dan buka status emoji.
- Di ponsel kecil (375 dp), besar dan tablet, periksa potret/lanskap, bahasa Indonesia dan RTL, TalkBack, keyboard fisik, teks 200%, animasi mati, sasaran 48 dp, inset dan posisi keyboard. Periksa juga daftar kosong, pemuatan dan jaringan putus.
- Geser, balas, pilih pesan, kirim ke Pesan Tersimpan, buka kembali, gunakan lampiran, rekam dan buka emoji. Periksa waktu dan centang pada wallpaper kustom.
- Bandingkan dua instalasi bersih dengan `-PMIUIX_UI=false` dan `true`, data serta perangkat sama, tanpa debugger. Catat waktu mulai, memori, p95 frame dan proporsi frame lambat saat gulir dan membuka chat. Selidiki kenaikan p95 di atas 5% atau frame lambat di atas satu poin persentase.

Permukaan netral membedakan daftar dan percakapan. Biru menandai tindakan utama dan pesan belum dibaca. Judul Miuix mengikuti skala teks sistem; jarak avatar dan teks memisahkan pengirim dari pratinjau. Baris Telegram mempertahankan posisi gestur dan daur ulang. Gelembung membedakan arah pesan lewat posisi dan warna. Transisi mengikuti kontrol Telegram yang sudah ada.
