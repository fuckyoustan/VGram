# VGram Beta Update Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Memungkinkan pembaruan langsung antargenerasi VGram Beta yang memakai kunci tetap.

**Architecture:** GitHub Actions menyediakan keystore ke Gradle hanya untuk Beta dan memeriksa hasil APK sebelum memanggil pengirim Telegram. Sidik jari tepercaya disimpan terpisah dari keystore.

**Tech Stack:** Android Gradle Plugin, JDK 21, Android Build Tools 36.0.0, Python, GitHub Actions.

**Spec:** [Rancangan pembaruan Beta](../specs/2026-12-25-vgram-beta-update-design.md)

## Global Constraints

- Tes dan build hanya di Actions. Distribusi `test` hanya ke Telegram, tanpa artefak GitHub, tag, atau rilis. Paket `com.vgram.app.beta`, label VGram Beta, `arm64-v8a`.
- Jangan mengubah FCM, data akun, UI, `candidate`, `release` atau kunci SoNara. Jangan merekam materi privat dalam Git, log atau percakapan.

## Review Focus

1. Secret hilang: hentikan pengiriman sebelum Gradle bisa memilih kunci sementara.
2. Sertifikat salah, hilang atau ganda: tolak APK.
3. Dua run berbeda menaikkan versi, percobaan ulang stabil, batas Android dihormati.
4. Build verifikasi dan pull request tetap dapat berjalan tanpa secret.
5. Berkas kunci sementara dibuang meskipun Gradle gagal.

---

### Task 1: Identitas dan pemeriksaan APK Beta

**Files:** `tests/test_beta.py`, `Tools/beta_guard.py`, `.github/workflows/apk.yml`, `TMessagesProj_App/build.gradle`, `README.md`.

**Interfaces:** `beta_code(run: int) -> int` dan `verify_beta(run: int, badging: str, certificates: str, expected: str) -> None`. Gunakan `ValueError` untuk input tidak sah.

- [ ] Tambahkan tes `assertEqual(beta_code(11), 74329)`, `assertEqual(beta_code(12), 74339)`, ulangi run 11, tolak run 0 dan kode di atas 2100000000. Uji `verify_beta` dengan keluaran `aapt` dan `apksigner`: versi salah, sidik jari kosong, berbeda atau ganda harus gagal.
- [ ] Jalankan `python3 -m unittest discover -s tests -v` lewat cabang sementara `verify/beta-update` tanpa distribusi. Pastikan kasus baru gagal karena pemeriksaan Beta belum ada.
- [ ] Buat `Tools/beta_guard.py` untuk mengekspor kode yang diharapkan dan memeriksa hasil APK. Pakai konfigurasi signing khusus debug Beta pada modul aplikasi. Pasok nomor versi dasar `7421 + GITHUB_RUN_NUMBER` hanya untuk Beta CI, pertahankan pengali dan digit varian dari plugin.
- [ ] Wajibkan empat secret `NIGHTLY_*` dan variabel `EXPECTED_NIGHTLY_SIGNER_SHA256` pada `test`. Gunakan `umask 077`, berkas di `RUNNER_TEMP` dan `trap` untuk penghapusan. Jalankan pemeriksaan sebelum `Tools/send_apk.py`.
- [ ] Uji di Actions dengan data sintetis untuk konfigurasi yang hilang dan kegagalan penandatanganan. Periksa `verify` tanpa secret dan pastikan berkas sementara hilang. Catat prosedur pemulihan dan batas instalasi lama di README. Commit perubahan terkait.

### Task 2: Kunci permanen dan distribusi

**Files:** Cadangan privat di luar repositori, `.github/workflows/apk.yml` untuk menghapus pemicu sementara, `docs/verification.md`.

**Interfaces:** `NIGHTLY_KEYSTORE_BASE64`, `NIGHTLY_STORE_PASSWORD`, `NIGHTLY_KEY_ALIAS`, `NIGHTLY_KEY_PASSWORD` dan `EXPECTED_NIGHTLY_SIGNER_SHA256` di `fuckyoustan/VGram`.

- [ ] Buat satu kunci khusus VGram Beta, simpan cadangan PKCS#12 terenkripsi dan lindungi kata sandi melalui akun Windows. Hindari menimpa cadangan atau konfigurasi yang ada.
- [ ] Konfigurasikan GitHub melalui klien resmi yang diotorisasi pengguna. Kirim nilai rahasia melalui stdin. Jika autentikasi diperlukan, serahkan langkah login kepada pemilik akun.
- [ ] Tinjau perubahan, hapus pemicu sementara, commit dan push `main`. Konfirmasi `verify`, sertifikat, versi, ABI, paket dan pengiriman Telegram di Actions. Pastikan nol artefak, tag dan rilis baru.
- [ ] Catat bukti CI dan pisahkan hasilnya dari pengujian pembaruan dua APK pada perangkat dengan sesi aktif.
