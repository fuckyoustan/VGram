# VGram Miuix Conversation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Terapkan susunan layar percakapan pilihan pengguna dengan tipografi dan tampilan Miuix.

**Architecture:** `ChatActivity` mengaktifkan tata letak percakapan pada komponen Telegram yang ada. Kotlin menghitung ruang yang tersedia, sedangkan View tetap memiliki data dan interaksi.

**Tech Stack:** Telegram Android 13.4.6, Java, Kotlin, Miuix 0.9.4, JUnit, unittest, GitHub Actions.

**Spec:** [Percakapan VGram](../specs/2026-12-26-vgram-percakapan-miuix-design.md)

## Global Constraints

- `BuildConfig.MIUIX_UI` membatasi perubahan View. Tanpa Compose per pesan, tanpa perubahan akun, data, navigasi utama atau pengaturan.
- Hormati tema per chat, wallpaper, ukuran huruf, radius pilihan, RTL, TalkBack dan pengurangan gerak. Area sentuh 48 dp, kontras teks minimal 4,5:1.
- Hanya GitHub Actions menjalankan tes dan build. Untuk verifikasi aktifkan sementara `verify/miuix-conversation` pada `.github/workflows/apk.yml` dan lewati `config` pada cabang itu. Pulihkan sebelum integrasi.
- Pertahankan paket `com.vgram.app.beta`, kunci dan aturan versi. APK uji hanya melalui Telegram, tanpa artefak, tag atau rilis publik.

## Review Focus

1. Nama panjang, status berubah dan teks 200% di 320 dp: avatar dan menu tetap terjangkau, termasuk RTL.
2. Info izin panggilan terlambat masuk, keluar dari pencarian atau seleksi: menu tetap dapat dipakai dan ikon tidak ganda.
3. Wallpaper dan tema berubah: kutipan, waktu dan hasil polling tetap terbaca.
4. Sel dipakai ulang untuk media, stiker atau suara: bentuk dan area sentuh mengikuti isi terbaru.
5. Papan ketik, batal rekam dan pratinjau: aksi yang terlihat sesuai dengan penerima sentuhan.

---

Jalur Java relatif terhadap `TMessagesProj/src/main/java/org/telegram/ui/`. Tes Kotlin berada di `miuix-ui/src/test/kotlin/`. Untuk setiap siklus, jalankan `python3 -m unittest discover -s tests -v` dan `./gradlew :miuix-ui:testDebugUnitTest :miuix-ui:assembleDebug :TMessagesProj:compileDebugJavaWithJavac --max-workers=2` melalui job `verify`. Gabungkan tes awal dalam satu push dan verifikasi integrasi setelah perubahan agar tidak mengulang build yang sama.

### Task 1: Header dan menu

**Files:** `ChatActivity.java`, `ActionBar/ActionBar.java`, `Components/ChatAvatarContainer.java`, `miuix-ui/src/main/kotlin/com/vgram/app/ui/ConversationLayout.kt`, `ConversationLayoutTest.kt`, `tests/test_conversation.py`.

**Interfaces:** `ConversationLayout.titleLeft(width: Int, left: Int, right: Int, title: Int): Int` dalam piksel dengan batas fisik kiri dan kanan yang harus disisakan.

- [ ] Uji `assertEquals(120, titleLeft(320, 48, 96, 80))`, `assertEquals(48, titleLeft(320, 48, 96, 360))`, `assertEquals(96, titleLeft(320, 96, 48, 360))`. Periksa pemasangan mode dan jalur menu `search`/`call` di `tests/test_conversation.py`.
- [ ] Pastikan Actions gagal pada kontrak header yang belum tersedia.
- [ ] Pusatkan judul dan status di ruang aman, tempatkan avatar di sebelah menu, sesuaikan posisi ikon terkait dan latar. Pakai izin panggilan dan mode toolbar Telegram saat visibilitas berubah.
- [ ] Pastikan kontrak dan kompilasi lulus di Actions. Periksa masuk/keluar pencarian dan seleksi pada perangkat.
- [ ] Commit `Center Miuix conversation titles and keep chat actions in the menu`.

### Task 2: Pesan dan warna

**Files:** `Cells/ChatMessageCell.java`, `Components/poll/buttons/PollButtonDrawable.java`, `Components/chat/layouts/ChatActivitySideControlsButtonsLayout.java`, `TMessagesProj/src/main/assets/miuix{day,night}.attheme`, `ConversationLayout.kt`, `PaletteTest.kt`, `ConversationLayoutTest.kt`, `tests/test_conversation.py`.

**Interfaces:** `ConversationLayout.radius(preferred: Int, height: Int): Int` membatasi radius dengan setengah tinggi komponen.

- [ ] Uji `assertEquals(8, radius(16, 16))`, `assertEquals(0, radius(0, 48))`, dan `assertTrue(ratio >= 4.5)` pada warna teks kutipan, suara, waktu dan pesan sistem kedua tema. Pastikan sel tetap memakai renderer media asli.
- [ ] Pastikan Actions mendeteksi warna atau metrik yang belum tersedia.
- [ ] Terapkan bentuk untuk kelompok pesan, kutipan, reaksi, polling dan kontrol suara. Petakan aksen, status, tanggal dan tombol gulir ke warna tema. Pertahankan pengukuran media, pengelompokan dan gestur.
- [ ] Pastikan Actions hijau. Periksa gulir bolak-balik antara media, suara dan stiker serta ganti wallpaper di perangkat.
- [ ] Commit `Style conversation content and side controls with Miuix theme colors`.

### Task 3: Kolom tulis dan rekaman

**Files:** `Components/ChatActivityEnterView.java`, `ChatActivity.java`, `ConversationLayout.kt`, `ConversationLayoutTest.kt`, `tests/test_conversation.py`, `docs/verification.md`.

**Interfaces:** `ConversationLayout.composerMode(recording: Boolean, preview: Boolean, send: Boolean): Int` mengembalikan `RECORDING`, `PREVIEW`, `SEND` atau `IDLE` dari status Telegram.

- [ ] Uji keempat mode termasuk `assertEquals(RECORDING, composerMode(true, false, true))`. Periksa pengaitan tombol rekam dan kirim dengan delegasi lama.
- [ ] Pastikan Actions gagal pada kontrak kolom tulis sebelum implementasi.
- [ ] Gambar kapsul dan aksi bundar terpisah mengikuti ukuran kontrol nyata, termasuk perekaman dan pratinjau. Pertahankan lampiran, emoji, timer, kunci, geser batal, mode video dan inset keyboard.
- [ ] Konfirmasi `verify` lulus untuk seluruh perubahan. Catat matriks perangkat di `docs/verification.md`, termasuk TalkBack, rotasi, teks 200%, keyboard, rekam, batal dan kirim.
- [ ] Commit `Align Miuix message input and recording controls with the chat layout`. Pulihkan workflow, periksa diff dan tinjau cabang sebelum integrasi. Periksa validasi paket, ABI, versi, sertifikat dan pengiriman Telegram pada Actions utama.
