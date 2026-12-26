# Percakapan VGram dengan Miuix

26 Desember 2026. Rancangan disetujui untuk layar percakapan pribadi, grup, channel, bot, dan Secret Chat.

## Referensi desain

- Sumber utama desain VGram: [Miuix](https://github.com/compose-miuix-ui/miuix.git). Cocokkan komponen, tipografi, warna, bentuk, jarak dan transisi dengan [versi 0.9.4](https://github.com/compose-miuix-ui/miuix/tree/v0.9.4) yang digunakan proyek (`top.yukonga.miuix.kmp:miuix-ui:0.9.4`).
- Tangkapan layar percakapan grup yang diberikan pengguna menentukan posisi elemen. Pertahankan wallpaper pengguna dan tema per percakapan. Ambil warna yang belum tersedia dari tema aktif, kemudian palet Miuix siang atau malam. Pertahankan ukuran teks dan pilihan bentuk pengguna.
- Energi 1, ritme 2, gerak 2. Pesan menjadi pusat perhatian. Jarak memisahkan kelompok pengirim, aksen menandai aksi dan status, transisi menjelaskan perubahan seperti mulai merekam. Hormati pengaturan pengurangan gerak.

## Pendekatan

Pengguna memilih penyesuaian komponen native Telegram agar susunan berubah sambil mempertahankan daur ulang pesan, gestur, media dan rekaman. Penggantian warna saja menyisakan posisi header lama. Penulisan ulang dengan Compose menambah risiko pada kelancaran gulir dan interaksi media. Hindari `ComposeView` per pesan.

## Susunan dan interaksi

1. **Header di atas wallpaper.** Tombol kembali bundar dan lencana belum dibaca di kiri, judul dan status dua baris di tengah, avatar bundar serta menu `⋮` di kanan. Avatar membuka profil. Menu menyediakan pencarian dan panggilan sesuai izin Telegram. Lapisan warna permukaan menjaga keterbacaan di wallpaper ramai. Sediakan ruang untuk ikon khusus dan gunakan elipsis untuk nama panjang. Toolbar Telegram mengambil alih pada pencarian, seleksi, edit dan mode khusus tanpa header ganda.
2. **Pesan.** Pesan masuk di kiri dengan avatar kelompok dan warna identitas pengirim sesuai konteks, pesan keluar di kanan dengan warna aksen lembut. Sudut membulat, waktu dan centang terbaca di dalam gelembung. Kapsul kecil di tengah menandai tanggal dan peristiwa. Stiker dan emoji besar tetap bebas latar. Kutipan di atas isi pesan memakai garis aksen dan dapat diketuk. Reaksi menempel di bawah, dengan jumlah dan interaksi asli.
3. **Polling dan suara.** Pertanyaan tebal mendahului opsi membulat, bilah hasil beraksen, persentase dan jumlah suara sesuai fase polling. Pesan suara memakai tombol putar bundar, gelombang, durasi dan waktu. Pertahankan pemungutan suara, pencarian posisi, kecepatan, media, unduhan dan gestur Telegram. Tombol bundar untuk kembali ke pesan terbaru mengambang di atas kolom tulis saat diperlukan.
4. **Kolom tulis.** Kapsul memuat emoji, teks dan lampiran. Tombol bundar terpisah di kanan berganti dari mikrofon ke kirim. Gunakan mode video dan aksi khusus sesuai status asli. Rekaman menampilkan titik merah, waktu dan petunjuk geser batal dalam bahasa aktif. Pertahankan tekan-tahan, kunci, batal, pratinjau, putar, hapus, dan kirim. Kolom mengikuti keyboard dan area aman.

## Penerimaan

- Dukung lebar 320 dp, teks 200%, RTL, TalkBack, keyboard dan target sentuh minimal 48 dp. Kontras teks biasa minimal 4,5:1. Periksa tampilan siang dan malam, wallpaper terang dan ramai, perubahan tema, rotasi, mode hemat animasi dan gulir cepat.
- Modul `:miuix-ui` menyediakan perhitungan tata letak murni. Telegram tetap menangani akun, data, input, izin, pilihan pengguna dan navigasi. Daftar chat, navigasi utama, Kontak, Profil dan Pengaturan tetap seperti sebelumnya.
- Seluruh tes dan kompilasi melalui GitHub Actions. Catat pemeriksaan interaksi perangkat terpisah. Pertahankan `com.vgram.app.beta`, kunci tetap dan aturan kenaikan versi. Distribusi uji hanya lewat Telegram tanpa artefak publik, tag atau GitHub Release.
