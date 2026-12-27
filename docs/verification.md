# Pemeriksaan VGram

## Tampilan iOS

Tes Kotlin memeriksa perhitungan tata letak, tema, nilai kaca, kontras lencana dan pilihan aksi. Tes Python memeriksa jalur integrasi di kode sumber. Keduanya tidak menjalankan gestur di Android.

Daftar berikut menunggu pengujian perangkat. Catat model perangkat, versi Android, tema, ukuran layar, skala teks dan hasil tiap kasus.

Pemeriksaan otomatis terbaru: run [52070657691](https://github.com/fuckyoustan/VGram/actions/runs/52070657691) meluluskan 45 tes Python, JVM, Rust/JNI, helper Kotlin, perakitan helper dan kompilasi Java Telegram. Tes `test_tabs_are_interactive_at_visible_endpoint` memeriksa bahwa tab tetap interaktif saat animasi mencapai faktor 1. Run tidak mendistribusikan APK; hasil perangkat di bawah tetap belum tersedia.

- [ ] Bandingkan instalasi baru dengan pembaruan dari Beta #22 (74439). Periksa akun, wallpaper, aksen khusus dan tab awal. Ulangi pembaruan setelah kegagalan salin wallpaper dan benturan ID aksen.
- [ ] Ganti akun dan folder. Kembali dari tab lain, lalu ketuk ulang Chat. Periksa folder pertama, posisi gulir, lencana dan Stories.
- [ ] Uji 320 dp, tablet dan lanskap dengan teks 200%, RTL, TalkBack, keyboard fisik dan pengurangan gerak. Periksa target 48 dp, fokus, inset dan keyboard layar.
- [ ] Ukur kontras di tema terang dan gelap dengan wallpaper kontras tinggi, termasuk saat kaca pada nilai minimum. Targetkan 4,5:1 untuk teks dan 3:1 untuk kontrol. Uji reset dan perangkat tanpa shader.
- [ ] Keluar dari pencarian Secret Chat saat nama berubah. Coba avatar, timer, menu, panggilan dan kembali. Periksa kondisi kosong, memuat, gagal, luring dan izin ditolak.
- [ ] Coba lampiran, emoji, menu bot, draf panjang, jadwal, balas, sunting, mode lambat dan rekaman terkunci. Mulai respons bot saat menahan Kirim, lalu lepas dan coba Stop. Pembatalan tidak boleh mengirim apa pun.
- [ ] Buka kartu pesan, coba reaksi, pilih beberapa pesan dan batalkan penghapusan. Geser, gulir, putar layar, angkat jari kedua, batalkan di luar dan periksa fokus. Hapus pesan atau cabut izin saat menggeser. Periksa bahwa aksi lama tidak berjalan.

## Pembaruan VGram Beta

[Verifikasi penandatanganan](https://github.com/fuckyoustan/VGram/actions/runs/51881788469) lulus pada `f682d30cc`. Dengan data sintetis, `test_beta.py` memeriksa kenaikan `versionCode` dari 74329 ke 74339, percobaan ulang, batas Android, konfigurasi yang hilang, penghapusan keystore saat build gagal, paket yang salah, serta sertifikat yang hilang, berbeda atau ganda.

Pada setiap pengiriman Beta, lihat langkah **Verifikasi APK, paket, label, ABI dan tanda tangan**. Cocokkan kode versi dengan `74219 + 10 × nomor run`, paket `com.vgram.app.beta`, label `VGram Beta` dan ABI `arm64-v8a`. Hanya satu sertifikat yang cocok dengan sidik jari tersimpan yang boleh lolos. Pastikan **Kirim APK ke Telegram** berhasil dan langkah GitHub Releases dilewati.

**Uji perangkat yang masih diperlukan:** gunakan dua APK berurutan yang memakai kunci tetap. Pada APK pertama, masuk dan pilih navigasi Mengambang. Buka APK kedua dari Telegram, pilih **Perbarui**, lalu periksa akun aktif, pengaturan, pesan dan notifikasi. Beta lama dari run #3 dan #10 memakai konfigurasi debug sementara. Jika Android melaporkan konflik tanda tangan, pastikan akses login dan amankan data lokal sebelum mempertimbangkan penghapusan aplikasi. Secret Chat terikat ke perangkat dan sesi.

## Riwayat sebelum perombakan iOS: beranda Chat Miuix

Di GitHub Actions, `HomeLayoutTest` menguji preferensi kosong atau rusak, lebar 320 dan 600 dp, inset 0 dan 24 dp, tab opsional, batas kelompok dan progres gulir. `PaletteTest` menghitung kontras teks pada tema Miuix siang dan malam. `test_home.py` memeriksa label bawaan dan Indonesia, ukuran sasaran sentuh, ruang label dan pemakaian margin judul saat kode Java memulihkan posisi gulir. Pemeriksaan sumber dan dimensi ini belum membuktikan tampilan pada perangkat.

[Verifikasi awal](https://github.com/fuckyoustan/VGram/actions/runs/51793928912) lulus pada `74cabc766`. [Pemeriksaan tambahan](https://github.com/fuckyoustan/VGram/actions/runs/51795330010) mendeteksi dua jalur pemulihan posisi yang melewatkan margin judul serta ukuran yang perlu disesuaikan. [Perbaikan `02452a611`](https://github.com/fuckyoustan/VGram/actions/runs/51795832199) lulus dengan tinggi area folder 50 dp, sasaran 48 dp dan ruang 30 dp untuk label navigasi.

Setelah tinjauan independen, [lima pemeriksaan integrasi baru](https://github.com/fuckyoustan/VGram/actions/runs/51796934774) gagal pada `4f553cf1f`. Pemeriksaan ini mencakup pergantian judul Stories, posisi pratinjau forum, tombol dan latar pencarian, judul kelompok saat transisi, serta keterangan lencana. Tes JVM juga memeriksa perubahan arah gulir dan posisi pratinjau berdasarkan tinggi teks yang terukur.

[Verifikasi `bcdaa114f`](https://github.com/fuckyoustan/VGram/actions/runs/51797886197) lulus setelah perbaikan keenam temuan. Job `verify` mencakup pemeriksaan integrasi, tes Miuix, kompilasi Java Telegram dan pemeriksaan urutan tugas JNI.

[Pemeriksaan lanjutan](https://github.com/fuckyoustan/VGram/actions/runs/51884659103) mendeteksi dua masalah setelah tombol berpindah ke header: judul Kontak terlalu sempit dan progres impor masih mengarah ke tombol bawah. [Verifikasi `7a0c5d029`](https://github.com/fuckyoustan/VGram/actions/runs/51884875044) lulus setelah lebar judul menyesuaikan ruang menu dan progres tampil pada tombol tulis di header.

| Pemeriksaan perangkat yang masih diperlukan | Hasil yang diharapkan |
| --- | --- |
| Pengaturan Chat, Daftar Chat, Gaya navigasi | Tetap saat instalasi baru. Mengambang berlaku saat kembali. Tab dan posisi gulir tetap sama. Pilihan bertahan setelah mulai ulang dan ganti akun. |
| Berita aktif atau nonaktif, Panggilan aktif atau nonaktif, akun berbeda | Ketuk, tekan lama, ketuk ulang dan geser membuka tujuan yang sesuai. Avatar dan lencana mengikuti akun. |
| Tanpa sematan, semua disematkan, campuran, sematan berbeda per folder | Satu judul per kelompok berisi chat. Seret, lepas sematan dan arsipkan tanpa memindahkan baris layanan ke kelompok. |
| Stories terbuka, tertutup, milik sendiri atau kosong | Satu judul saat menggulir. Aksi status, koneksi, pencarian, tulis dan pilih banyak tetap tersedia pada mode yang sesuai. |
| Kedua gaya navigasi, gestur dan tiga tombol, layar 320 dp hingga tablet | Chat terakhir dan tombol tulis dapat dijangkau, termasuk saat pembaruan aplikasi tersedia. |
| Navigasi Mengambang pada 320 dp, 390 dp dan tablet | Jarak kiri dan kanan sama, bilah paling lebar 344 dp. Label, avatar, ikon dan lencana tetap di dalam bilah. Tetap mengisi lebar konten. |
| Header Chat dan Kontak | Tulis pesan dan tambah kontak dapat dibuka dari header tanpa tombol bawah ganda. Periksa judul pada 320 dp, progres saat impor kontak dimulai dan selesai, daftar kontak kosong, pencarian, seleksi, akun dibekukan, Stories dan pemilih kontak. |
| Profil sendiri dan Pengaturan | Edit profil tersedia sekali di header. Periksa semua tujuan kelompok akun dan perangkat, notifikasi dan privasi, chat dan folder, serta bahasa. Periksa juga profil pengguna lain. |
| Baris pertama setiap kelompok tepat di tepi atas | Terima pesan, pindah folder, buka kembali daftar dan ubah posisi sematan. Judul tidak berulang dan daftar tidak bergeser sebesar tinggi judul. |
| Teks 200%, bahasa RTL, keyboard fisik, TalkBack, animasi nonaktif | Periksa nama panjang, ikon status, label navigasi dan folder. Fokus terlihat, tujuan terbaca dan aksi bisa dijalankan tanpa sentuhan. |
| Balik arah saat menutup Stories, lalu lepaskan jari | Judul Chat kembali tanpa bertumpuk dengan judul Stories. |
| Buka dan tutup forum dengan dan tanpa label pada skala teks 200% | Judul kelompok tetap terlihat saat transisi. Topik, pratinjau dan gambar kecil tidak bertumpuk. |
| Pencarian biasa, filter aktif dan seleksi hasil | Latar pencarian tetap terlihat. TalkBack membacakan aksi tombol 48 dp sesuai keadaan: tutup pencarian, hapus filter atau akhiri seleksi. |
| TalkBack pada tab Chat dan Kontak | Jumlah chat yang belum dibaca dan kebutuhan izin kontak terdengar saat relevan. Keterangan hilang setelah dibaca atau izin diberikan. |

Judul besar menunjukkan halaman aktif dan mengecil agar ada ruang saat membaca. Jarak antarbagian memisahkan sematan tanpa menambah indeks chat. Permukaan terang atau gelap mengikuti tema pengguna. Garis bawah menunjukkan folder aktif. Bayangan tipis membedakan bilah mengambang dari konten di bawahnya. Kedua gaya memakai kembali ikon, lencana dan pager Telegram agar tujuan, penghitung dan gestur mengikuti akun. Ruang bawah konten tetap 72 dp untuk kedua gaya sehingga perubahan gaya tidak menggeser daftar. Pada gaya Tetap, 8 dp tersisa di atas bilah.

## Tema dan percakapan

Job `verify` di [GitHub Actions](../.github/workflows/apk.yml) menguji prioritas warna, kontras pasangan teks pada aset siang/malam, dan kondisi judul. Pemeriksaan berikut masih membutuhkan APK dan perangkat.

- Instal baru dan buka kembali setelah memilih tema lain. Uji mode terang, gelap, otomatis, tema per chat dan pratinjau yang dibatalkan. Bandingkan warna, wallpaper dan ukuran teks sebelum dan sesudah batal.
- Gunakan akun biasa dan Premium, dengan dan tanpa stories. Periksa satu judul saja saat berpindah tab, akun, arsip, status koneksi, seleksi, pencarian dan rotasi. Ketuk judul, cari, tulis, dan buka status emoji.
- Di ponsel kecil (375 dp), besar dan tablet, periksa potret/lanskap, bahasa Indonesia dan RTL, TalkBack, keyboard fisik, teks 200%, animasi mati, sasaran 48 dp, inset dan posisi keyboard. Periksa juga daftar kosong, pemuatan dan jaringan putus.
- Geser, balas, pilih pesan, kirim ke Pesan Tersimpan, buka kembali, gunakan lampiran, rekam dan buka emoji. Periksa waktu dan centang pada wallpaper kustom.
- Bandingkan dua instalasi bersih dengan data dan perangkat yang sama, tanpa debugger. Keduanya harus memakai tampilan iOS bawaan. Catat waktu mulai, memori, p95 frame dan proporsi frame lambat saat gulir dan membuka chat. Selidiki kenaikan p95 di atas 5% atau frame lambat di atas satu poin persentase.

Permukaan netral membedakan daftar dan percakapan. Biru menandai tindakan utama dan pesan belum dibaca. Judul percakapan mengikuti skala teks sistem; jarak avatar dan teks memisahkan pengirim dari pratinjau. Baris Telegram mempertahankan posisi gestur dan daur ulang. Gelembung membedakan arah pesan lewat posisi dan warna. Transisi mengikuti kontrol Telegram yang sudah ada.

### Matriks layar percakapan iOS

[Pemeriksaan awal](https://github.com/fuckyoustan/VGram/actions/runs/51918578954) lulus pada `4dbe39eb6`. Setelah tinjauan independen, [delapan pemeriksaan sumber](https://github.com/fuckyoustan/VGram/actions/runs/51921951681) gagal pada `48c05a7e2`. Tes ini memeriksa kaitan antara kontrol Android dan logika tata letak. Tes JVM menghitung ruang judul dan tinggi header serta mengukur kontras warna aset pada gelembung biasa dan terpilih.

[Verifikasi perbaikan `739728222`](https://github.com/fuckyoustan/VGram/actions/runs/51922814520) lulus setelah perubahan pada tombol Stop bot, jarak tombol lampiran, pengukuran header, sasaran sentuh avatar dan timer, warna pesan serta radius media. Job `verify` meluluskan 46 tes Python, 2 tes Rust, pemeriksaan JVM dan JNI, tes helper Kotlin serta kompilasi Java Telegram. Semua job distribusi dilewati. Run ini tidak menghasilkan APK atau artefak unduhan.

Telegram tetap menggambar gelembung teks, kutipan, reaksi dan kontrol suara. Batas radius gambar mengikuti sisi terpendek media. Saat merekam, meninjau rekaman atau mengirim pesan berbayar, kolom tulis memakai latar penuh agar kontrol asli tetap muat.

Belum diuji di perangkat. Catat model, versi Android, versi Beta dan hasil tiap baris. Ulangi dalam tema siang dan malam.

| Kondisi | Tindakan dan hasil yang diperiksa |
| --- | --- |
| Ponsel 320 dp, teks 200%, RTL, TalkBack | Buka chat pribadi, grup, channel, bot dan Secret Chat. Nama panjang terpotong dengan elipsis. Perubahan status tidak menggeser avatar ke menu. Periksa urutan fokus, label, tombol kembali dan sasaran sentuh 48 dp. |
| Secret Chat dan grup | Ubah nama dan tunggu indikator mengetik. Periksa ikon gembok, judul dan status saat menutup pencarian. Dengan TalkBack, pilih timer dan avatar secara terpisah. Pastikan masing-masing membuka pengaturan waktu dan profil. |
| Bot sedang merespons | Ketik draf baru. Ketuk lalu uji tekan lama di tepi atas dan kiri tombol Stop. Draf tetap tersimpan dan menu kirim tidak terbuka. Periksa fokus TalkBack saat tombol kirim aktif kembali. |
| Lampiran, jadwal, tombol bot dan notifikasi channel | Ketuk sisi yang berdekatan pada setiap pasangan tombol. Pastikan hanya aksi yang dipilih berjalan dan teks tidak tertutup. |
| Pesan keluar biasa dan terpilih | Baca waktu, durasi suara, kutipan media, bilah polling dan tautan hasil. Ulangi untuk pesan masuk, lalu gulir bolak-balik antara foto dengan keterangan panjang, stiker dan video bulat. |
| Jaringan lambat, lalu tersambung | Buka profil dari avatar. Setelah info pengguna dimuat, cek izin panggilan dan pencarian di menu. Masuk dan keluar dari pencarian, seleksi dan edit. Pastikan hanya satu toolbar muncul. |
| Wallpaper terang dan ramai, tema khusus | Ganti tema sambil menggulir cepat melewati tanggal, kutipan, reaksi, album, stiker dan pesan suara. Periksa warna, sudut kelompok, waktu dan centang. Pilih opsi polling, buka hasil, putar suara dan geser posisi pemutaran. |
| Rotasi, animasi dinonaktifkan, keyboard layar dan fisik | Buka emoji, lampiran dan balasan. Ketik beberapa baris, hapus lalu kirim. Cek posisi kapsul, mikrofon, kirim dan tombol pesan terbaru terhadap keyboard dan bilah navigasi. |
| Mikrofon dan kamera diizinkan, lalu ditolak | Tekan lama, geser batal, kunci, jeda, putar pratinjau, hapus dan kirim rekaman. Ulangi dalam mode video. Periksa timer dan petunjuk, serta pastikan penolakan izin mengembalikan kontrol yang dapat diketuk. |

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
