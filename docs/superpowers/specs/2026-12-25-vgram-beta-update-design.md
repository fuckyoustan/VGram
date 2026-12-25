# Pembaruan VGram Beta tanpa instal ulang

Tujuannya agar pengguna dapat membuka APK Beta berikutnya dari Telegram, memilih **Perbarui**, lalu melanjutkan sesi dan pengaturan yang sama. Pertahankan `com.vgram.app.beta`, label VGram Beta dan ARM64. Semua tes dan build hanya di GitHub Actions. APK uji hanya dikirim melalui Telegram.

## Pilihan pendekatan

Pengguna memilih satu kunci tetap khusus Beta. Kunci debug sementara mengikuti runner sehingga sertifikat bisa berubah setiap build. Memakai kunci rilis untuk Beta akan membuka akses kunci produksi ke build debug. Mengganti nama paket memungkinkan pemasangan berdampingan tetapi membuat penyimpanan terpisah.

## Identitas dan batas migrasi

Build #3 dan #10 memakai runner berbeda, konfigurasi debug bawaan dan `versionCode` 74219. Sertifikat kedua APK belum dibandingkan. Perbedaan tanda tangan adalah dugaan utama. Jika ada cadangan kunci asli yang cocok dengan instalasi, utamakan itu. Tanpa kunci asli, Android akan menolak pembaruan pertama jika sertifikatnya berbeda. APK lama hanya memuat sertifikat publik. Jangan menghapus aplikasi otomatis. Ingatkan pengguna tentang akses login, Secret Chat dan data lokal sebelum penggantian sekali itu.

## Konfigurasi seperti SoNara

Ikuti [workflow SoNara](https://github.com/fuckyoustan/SoNara/blob/33721f23775ff71e57664d8078504970e359cdfd/.github/workflows/build.yml#L240-L276) dengan empat GitHub Actions Secrets pada repositori VGram: `NIGHTLY_KEYSTORE_BASE64`, `NIGHTLY_STORE_PASSWORD`, `NIGHTLY_KEY_ALIAS` dan `NIGHTLY_KEY_PASSWORD`. Gunakan kunci khusus VGram Beta. Pertahankan kunci SoNara dan rilis VGram secara terpisah. Simpan cadangan keystore terenkripsi di luar Git. Catat sidik jari publik sertifikat di Actions Variables sebagai `EXPECTED_NIGHTLY_SIGNER_SHA256`. Jangan menampilkan materi privat di log atau percakapan, menimpa kunci yang sudah ada atau membuat kunci baru otomatis saat build.

Gunakan `74219 + 10 × GITHUB_RUN_NUMBER` untuk `versionCode` Beta agar digit varian ARM64 tetap 9. Percobaan ulang run yang sama mempertahankan nomor yang sama. Periksa paket, ABI, label, kode versi dan satu sertifikat yang tepat sebelum mengirim. Hentikan distribusi jika konfigurasi kosong, salah atau sertifikat berubah. Hapus salinan sementara dari runner. Pertahankan konfigurasi `candidate`, `release`, FCM dan alur verifikasi tanpa secret.

## Penerimaan

Actions harus menunjukkan dua nomor run berurutan menghasilkan kode yang naik, menolak sertifikat lain, dan memeriksa APK Beta sebenarnya sebelum pengiriman. Konfirmasi akhir pada perangkat memakai dua APK berkunci tetap: pembaruan berhasil dengan sesi dan pengaturan sebelumnya. Catat secara terpisah jika pengujian perangkat belum dilakukan.
