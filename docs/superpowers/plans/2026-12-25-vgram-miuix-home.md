# VGram Miuix Home Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Terapkan beranda A di VGram dengan navigasi Tetap atau Mengambang yang tersimpan.

**Architecture:** Modul `miuix-ui` menyediakan komponen Compose dan keputusan tata letak yang bisa diuji dari JVM. Host Java Telegram tetap menangani navigasi, data, gestur dan daur ulang baris.

**Tech Stack:** Android 23+, Kotlin, Miuix 0.8.7, Compose 1.10.5, Java 17, GitHub Actions.

**Spec:** [Rancangan beranda VGram](../specs/2026-12-25-vgram-miuix-home-design.md)

## Global Constraints

- Hanya GitHub Actions untuk tes dan build. Gunakan `verify` tanpa distribusi untuk pemeriksaan awal dan alur `test` yang ada untuk APK akhir melalui Telegram.
- Gunakan Miuix sebagai satu-satunya acuan visual. Pertahankan tema aktif, wallpaper, lokalisasi, TalkBack, RTL, ukuran teks sampai 200%, target 48 dp dan pengurangan gerak.
- Jangan ubah FCM, mesin Telegram, kredensial, identitas paket, konfigurasi rilis atau Rust. Jangan simpan isi chat di modul UI.
- Jalur Java berikut relatif terhadap `TMessagesProj/src/main/java/org/telegram/ui/`. Jalur Kotlin produksi relatif terhadap `miuix-ui/src/main/kotlin/com/vgram/app/ui/`; tes relatif terhadap `miuix-ui/src/test/kotlin/`.

## Review Focus

1. Preferensi kosong atau rusak menghasilkan Tetap. Ganti gaya lalu kembali ke tab yang sama tanpa kehilangan posisi.
2. Tab berita, panggilan dan profil berubah saat berganti akun. Tombol, tekan lama, lencana dan pager tetap sesuai.
3. Layar sempit dengan navigasi gestur masih bisa menggulir ke chat terakhir di kedua gaya.
4. Sematan tiap folder berbeda. Arsip dan baris saran tidak menjadi bagian kartu atau menggeser indeks.
5. Stories, pencarian, seleksi dan status koneksi tidak menampilkan dua judul atau menghilangkan aksi.

---

### Task 1: Pilihan dan bilah navigasi

**Files:** `HomeLayout.kt`, `HomeLayoutTest.kt`, `MainTabsActivity.java`, `MainTabsLayout.java`, `Components/glass/GlassTabView.java`, `ThemeActivity.java`, `TMessagesProj/src/main/res/values{,-in}/strings.xml`.

- [ ] Tambah kasus `assertFalse(HomeLayout.floating(null))`, `assertFalse(HomeLayout.floating(42))`, `assertTrue(HomeLayout.floating("floating"))`. Uji ruang bilah dengan 0 dan 24 dp inset, lebar 320 dan 600 dp, serta susunan tab saat berita/panggilan aktif.
- [ ] Jalankan tes baru di Actions sebelum implementasi. Harapkan kegagalan terkait kebijakan tata letak yang belum ada.
- [ ] Buat `HomeLayout.floating(value: Any?): Boolean` dengan akses statis Java. Simpan `fixed` atau `floating` sekali di pengaturan utama global, dengan pilihan tunggal di Daftar Chat. Terapkan saat kembali tanpa membuat ulang pager.
- [ ] Pakai tampilan bilah Miuix 64 dp selebar konten atau mengambang dengan margin adaptif. Ukur ruang sistem sekali; gunakan daftar tab, posisi dan aksi yang sudah dimiliki host. Jangan pasang dua bilah sekaligus.
- [ ] Commit perubahan terkait dan periksa job `verify`: tes pilihan, ukuran, tab serta kompilasi Java harus lulus.

### Task 2: Daftar chat berkelompok

**Files:** `HomeLayout.kt`, `HomeLayoutTest.kt`, `Adapters/DialogsAdapter.java`, `Cells/DialogCell.java`, `DialogsActivity.java`, sumber string tahap 1.

- [ ] Uji `section(previous: Int, current: Int, next: Int): Int` untuk awal/akhir kelompok, satu baris, tidak ada chat, semua tersemat, campuran, batas folder, arsip serta baris layanan. Uji peralihan setelah batal semat.
- [ ] Periksa kegagalan tes baru di Actions. Gunakan status `ItemInternal.pinned` per folder serta jenis baris untuk menentukan sudut luar dan label. Jangan menambah item data atau mengubah indeks.
- [ ] Terapkan margin 12 dp, radius 16 dp, avatar 48 dp dan baris minimal 74 dp pada daftar utama dan folder. Pertahankan mode tiga baris, status, pratinjau, gestur serta penyorotan. Bersihkan keadaan kelompok saat baris dipakai ulang.
- [ ] Commit dan periksa `verify`. Uji sematan dan kompilasi harus lulus; catat pemeriksaan visual atas seret, geser, arsip dan baris terakhir yang belum tersedia.

### Task 3: Header, pencarian, Stories dan folder

**Files:** `MiuixHeader.kt`, `HeaderMode.kt`, `HeaderModeTest.kt`, `ActionBar/ActionBar.java`, `DialogsActivity.java`, `Components/FragmentSearchField.java`, `Components/FilterTabsView.java`, `docs/verification.md`.

- [ ] Tambah tes mode judul besar/ciut, dengan dan tanpa Stories, serta mode pencarian, seleksi dan pratinjau. Pastikan batas gulir mengembalikan progres 0 sampai 1, termasuk saat tinggi nol. Konfirmasi kegagalan awal melalui Actions.
- [ ] Sinkronkan satu judul Miuix 32 sp dengan gulir `DialogsActivity`. Sesuaikan bidang pencarian dan tab folder dengan Miuix. Pertahankan kontrol tulis, menu, Stories, status koneksi dan perilaku toolbar khusus. Batasi gaya baru ke host yang dimaksud.
- [ ] Catat matriks visual di `docs/verification.md`; periksa `verify` termasuk `:miuix-ui:testDebugUnitTest :miuix-ui:assembleDebug :TMessagesProj:compileDebugJavaWithJavac`. Tinjau perubahan dari `562e13999` sebelum mengirim hasil ke `main`.
- [ ] Pastikan alur `test` GitHub Actions menghasilkan APK ARM64 yang dikirim hanya ke Telegram. Bedakan hasil kompilasi dari verifikasi tampilan pada perangkat.
