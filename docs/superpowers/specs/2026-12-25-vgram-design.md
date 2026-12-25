# VGram untuk Android

Perubahan ini menggantikan nama dan paket pada rancangan awal. Rilis memakai `VGram` (`com.vgram.app`), pengujian memakai `VGram Beta` (`com.vgram.app.beta`) agar keduanya bisa dipasang berdampingan. Tema Miuix dan namespace internal Telegram dipertahankan.

## Pilihan distribusi

Mengikuti pengiriman SoNara, bot mengirim satu APK ARM64 dengan identitas commit dan SHA-256. Bot API standar cukup sampai 50.000.000 byte. Pengguna memilih MTProto untuk APK yang lebih besar agar penerima mendapat satu berkas tanpa menyiapkan server tambahan. Sesi bot hanya ada di memori runner. Gunakan bot khusus distribusi yang bisa mengirim dokumen ke tujuan.

Semua tes dan build berjalan di GitHub Actions. Push ke `main` dan pilihan manual `test` hanya mengirim APK ke Telegram. Tag versi atau pilihan manual `release` menerbitkan APK bertanda tangan dan checksum di GitHub Releases serta mengirim APK yang sama ke Telegram. Pemeriksaan pull request berjalan tanpa rahasia. Rilis memerlukan konfirmasi verifikasi FCM. Riwayat eksekusi Actions tetap tersedia untuk diagnosis.
