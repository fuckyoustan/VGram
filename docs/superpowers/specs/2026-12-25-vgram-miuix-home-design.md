# VGram: beranda Miuix dan pilihan navigasi

Tujuan perombakan VGram adalah memakai desain [Miuix 0.8.7](https://github.com/compose-miuix-ui/miuix/tree/v0.8.7) di seluruh antarmuka. Tahap pertama mencakup beranda, navigasi tab utama dan pengaturan gayanya. Perubahan tata letak harus terlihat juga setelah pengguna memperbarui aplikasi dengan tema lama. Pertahankan palet pilihan, wallpaper dan tema per chat. Jangan mengubah autentikasi, mesin pesan, FCM, performa pencarian atau distribusi APK.

## Pendekatan

Pengguna memilih gaya A: judul besar dan kelompok percakapan terpisah agar chat tersemat mudah ditemukan. Gaya B menampilkan lebih banyak baris, tetapi mengurangi pemisahan kelompok. Hanya bilah mengambang dari B yang menjadi opsi. Daftar, judul dan folder selalu mengikuti A.

## Beranda

- Gunakan `TopAppBar` besar (judul 32 sp, tepi 26 dp) yang menyusut saat daftar bergulir. Judul Chat mengikuti bahasa aplikasi. Sediakan akses tulis pesan, menu dan pencarian dari aksi Telegram. Bidang pencarian Miuix berada di bawah judul. Pertahankan Stories dan tab folder sesuai data pengguna. Jangan tambahkan folder atau tab contoh saat kosong.
- Susun satu permukaan `Card` per kelompok dengan sudut luar 16 dp dan margin samping 12 dp. Tampilkan **Disematkan** dan **Terbaru** hanya untuk kelompok yang berisi chat. Gunakan status sematan folder aktif. Arsip, saran dan baris layanan tetap berada pada posisi semula, di luar kelompok percakapan. Cegah judul yatim dan pengulangan judul setelah daur ulang baris.
- Pertahankan nama, waktu, pratinjau, lencana belum dibaca, tanda bisu, status mengetik, draf, centang serta preferensi dua/tiga baris. Acuan: avatar 48 dp, nama 17 sp, cuplikan 14 sp, tinggi minimum 74 dp untuk dua baris. Izinkan tinggi tumbuh. Pertahankan geser, pilih banyak, tekan lama dan seret untuk mengurutkan sematan.
- Saat pencarian, seleksi, pratinjau, overlay koneksi, status emoji dan peralihan layar, tiap aksi hanya punya satu sasaran yang terlihat dan terbaca TalkBack. Pertahankan perilaku Telegram tanpa menumpuk dua header. Tata letak kelompok berlaku untuk daftar chat utama dan folder, bukan hasil pencarian atau pemilih tujuan.

## Navigasi bawah

Di Pengaturan → Pengaturan Chat → Daftar Chat, tambahkan **Gaya navigasi** dengan dua pilihan tunggal. **Tetap** menjadi bawaan: `NavigationBar` padat, selebar area konten, tinggi acuan 64 dp ditambah ruang sistem. **Mengambang** memakai `FloatingNavigationBar` di atas area gestur dengan jarak tepi adaptif dan bayangan tipis supaya bilah dapat dibedakan dari chat. Kedua gaya menggunakan ikon dan teks, menandai pilihan dengan warna serta bobot. Usulan: simpan satu nilai per instalasi di preferensi UI global; nilai hilang/tak dikenal kembali ke Tetap. Berlaku langsung saat kembali, bertahan setelah aplikasi dibuka ulang dan saat berganti akun.

Pertahankan tab dinamis, urutan, penghitung, avatar akun, geser antartab, tekan lama, ketuk ulang untuk menggulir ke atas, posisi gulir, serta tab aktif. Terapkan gaya di semua layar pemilik bilah utama. Jangan memunculkan bilah baru di layar yang sebelumnya tidak memilikinya. Hitung jarak bawah dari ukuran bilah dan inset sistem satu kali. Chat terakhir, tombol aksi dan area gestur tidak terhalang. Bila ruang sempit, kurangi margin mengambang sebelum mengurangi ruang label. Hormati susunan tablet dan RTL.

## Integrasi dan penerimaan

`miuix-ui` menyediakan komponen Compose dan ukuran bersama; `MainTabsActivity` tetap mengatur pager dan aksi, `ThemeActivity` menyediakan pilihan, `DialogsActivity` mengatur gulir dan inset. Pertahankan `DialogsAdapter` dan `DialogCell` daur ulang dengan bentuk dan jarak Miuix untuk menghindari komposisi per baris dan perubahan indeks dialog. Tema aktif memasok warna bersama. Gunakan lokalisasi Telegram dan string Indonesia untuk label baru. Jangan menyimpan isi chat dalam preferensi UI.

Semua pengujian dan build hanya melalui GitHub Actions. Uji matriks sematan kosong/semua/campuran dan per folder, preferensi hilang/valid/rusak, pemetaan tab dinamis serta inset kedua gaya. Periksa kedua tema, skala teks sampai 200%, lebar sempit, tablet, RTL, target sentuh minimal 48 dp, TalkBack, pengurangan animasi, keadaan memuat/kosong/gagal, pencarian dan seleksi. Catat yang belum terverifikasi secara visual. APK uji mengikuti alur Telegram yang ada.

Tahap berikutnya menerapkan pola yang sama ke percakapan dan kolom pesan, profil dan pengaturan, lalu layar sekunder termasuk kontak, panggilan, media, dialog dan login. Tahap pertama belum mencakup migrasi layar-layar tersebut.
