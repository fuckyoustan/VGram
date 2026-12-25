# Miuix Chat Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Hasilkan fork Telegram Android dengan tema Miuix, pencarian lokal Rust yang dapat diukur, dan FCM mengikuti dikafarabian/tgclient.

**Architecture:** Telegram tetap memiliki sesi, penyimpanan, navigasi, notifikasi dan RecyclerView. Modul Compose menyediakan komponen Miuix; Rust menyaring nama lokal melalui JNI di antrean pencarian.

**Tech Stack:** Java 17, Kotlin, Android Gradle Plugin, Miuix Compose, Rust cdylib, cargo-ndk, Firebase Messaging.

**Spec:** [Rancangan fork](../specs/2026-12-25-telegram-miuix-design.md)

## Global Constraints

- Telegram `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7` (13.4.6), SDK 36, Build Tools 36.0.0, minSdk 23, NDK 27.2.12479018, CMake 3.22.1. Pertahankan arm64-v8a, armeabi-v7a, x86 dan x86_64.
- Miuix v0.9.4 sebagai sasaran awal. Catat versi yang kompatibel bila metadata tidak cocok. entinyGram hanya untuk fitur lanjutan. Acuan FCM khusus `dikafarabian/tgclient@2a72b0f27ccdc0da0f8e14df9f3bd5035db54cfe`.
- `com.telegrammiuix` dan `com.telegrammiuix.beta`, ikon sendiri, label Miuix Chat, atribusi GPL dan status klien tidak resmi. Tanpa push Git atau rilis publik. Jangan masukkan rahasia ke Git, keluaran pengujian atau log.
- `J` di bawah = `TMessagesProj/src/main/java/org/telegram`, `K` = `miuix-ui/src/main/kotlin/com/telegrammiuix/ui`. Jalankan Gradle dengan wrapper upstream. Gunakan JDK 21 untuk Gradle dan target bytecode 17.

## Review Focus

1. Konfigurasi Firebase hilang atau paket salah harus menghentikan build aplikasi tanpa menghalangi pengujian tema.
2. Pratinjau tema yang dibatalkan mengembalikan palet sebelumnya tanpa mengganti wallpaper.
3. Pencarian, stories, tab dan seleksi tidak boleh bertumpuk dengan judul Compose.
4. Kueri lama yang selesai usai pergantian akun tidak boleh menampilkan nama akun sebelumnya.
5. Callback token dan push berulang tidak boleh memicu notifikasi rangkap atau membocorkan data.

---

### Task 1: Fork dan build khusus aplikasi

**Files:** `.gitignore`, `.gitmodules`, `gradle.properties`, `TMessagesProj{,_App}/build.gradle`, `J/messenger/BuildVars.java`, `TMessagesProj/src/main/res/values/strings.xml`, `TMessagesProj_App/src/main/res/`, `tools/firebase_config.py`, `tests/test_firebase_config.py`, `.github/workflows/apk.yml`.

**Interfaces:** Gunakan SHA upstream; hasilkan `validate(config: dict, package: str) -> None` dan `:TMessagesProj_App:assembleAfatDebug`.

- [ ] Selamatkan semua file tak terlacak ke arsip lokal di luar build dan cocokkan SHA-256 sebelum memindahkannya. Gabungkan riwayat upstream dan dokumen. Pastikan `git merge-base --is-ancestor 4a0740dc2 HEAD` berhasil dan 28 gitlink terpelihara. Inisialisasi submodul rekursif termasuk Media3.
- [ ] Tulis `test_package`: `validate({'client':[{'client_info':{'android_client_info':{'package_name':'com.telegrammiuix.beta'}}}]}, 'com.telegrammiuix.beta')` berhasil, `validate({}, 'com.telegrammiuix')` dan paket lain memicu `ValueError`. Uji file lokal yang sudah ada tetap identik setelah build gagal.
- [ ] Jalankan `python -m unittest discover -s tests` dan pastikan tes gagal sebelum validator tersedia.
- [ ] Terapkan identitas dan ikon fork, keluarkan contoh kunci dan JSON kedua modul dari indeks, gunakan nilai API pengembang dari konfigurasi privat, tanda tangan debug lokal dan kunci rilis sendiri. Validasi paket dan konfigurasi sebelum build aplikasi. Terapkan plugin Google Services hanya pada modul aplikasi target. CI memasang `GOOGLE_SERVICES_JSON` di `TMessagesProj_App/google-services.json` dan membersihkan file buatannya dalam blok `always()`.
- [ ] Ulangi tes Python sampai lulus. Uji build tanpa konfigurasi: harus ada kesalahan konfigurasi spesifik. Dengan konfigurasi sendiri, periksa paket dan satu penerima FCM di manifest gabungan APK.
- [ ] Commit terbatas `git commit -m "build: fork Telegram Android dan konfigurasi Firebase aplikasi"` setelah memeriksa daftar file staged.

### Task 2: Tema terang dan gelap

**Files:** `settings.gradle`, `build.gradle`, `miuix-ui/build.gradle.kts`, `K/MiuixHeader.kt`, `K/Palette.kt`, `miuix-ui/src/test/kotlin/PaletteTest.kt`, `J/ui/ActionBar/Theme.java`, `TMessagesProj/src/main/assets/miuix{day,night}.attheme`.

**Interfaces:** `resolveColor(chat: Int?, global: Int?, fallback: Int): Int` dan `MiuixHeader.create(context: Context, title: String, color: Int): View` dipanggil Java.

- [ ] Tulis `precedence`: `assertEquals(1, resolveColor(1,2,3))`, `assertEquals(2, resolveColor(null,2,3))`, `assertEquals(3, resolveColor(null,null,3))`. Uji kontras teks normal ≥ 4,5:1 di kedua palet warna.
- [ ] Jalankan `./gradlew :miuix-ui:testDebugUnitTest`, verifikasi fungsi belum tersedia.
- [ ] Pasang Compose dengan plugin Kotlin serasi, cek `miuix-ui` dari Maven Central. Terapkan `MiuixTheme` dan judul terlokalisasi. Daftarkan kedua aset sebagai tema awal untuk instalasi baru. Ambil warna dari tema aktif dan kembalikan warna sebelumnya ketika pratinjau dibatalkan.
- [ ] Ulangi tes dan `./gradlew :miuix-ui:assembleDebug`. Uji tema lama → pratinjau → batal: nilai warna dan wallpaper kembali, ukuran teks tetap.
- [ ] Commit `git commit -m "feat: tema Miuix terang dan gelap"`.

### Task 3: Daftar dan percakapan

**Files:** `J/ui/{DialogsActivity,MainTabsActivity,ChatActivity}.java`, `J/ui/Cells/{DialogCell,ChatMessageCell}.java`, `J/ui/Components/ChatActivityEnterView.java`, `K/HeaderMode.kt`, `miuix-ui/src/test/kotlin/HeaderModeTest.kt`, `docs/verification.md`.

**Interfaces:** Gunakan `MiuixHeader.create`; `showHeader(main: Boolean, busy: Boolean): Boolean` mengatur pemilik judul. Host meneruskan tema dan event ke View yang aktif.

- [ ] Tulis `onlyMainIdle`: `assertTrue(showHeader(true,false))`, `assertFalse(showHeader(false,false))`, `assertFalse(showHeader(true,true))`. Dokumentasikan pengujian UI pada dua jenis akun, stories, seleksi, pencarian dan rotasi: hanya satu judul terlihat.
- [ ] Jalankan `./gradlew :miuix-ui:testDebugUnitTest` dan konfirmasi kegagalan tes baru.
- [ ] Hubungkan judul Compose ke ActionBar utama, pertahankan aksi pencarian/tulis, status koneksi dan tab. Lepas komposisi saat host dibuang. Sesuaikan inset, tab, baris dan lencana, lalu header percakapan, gelembung, waktu, centang dan kolom tulis melalui gaya Miuix. Pertahankan gesture dan daur ulang View. Sediakan sakelar build pembanding.
- [ ] Ulangi tes lalu uji perangkat: Indonesia/RTL, TalkBack, teks besar, sasaran sentuh 48 dp, keyboard, swipe, balas, kirim ke Pesan Tersimpan, buka kembali, rotasi dan ganti akun. Ukur p95 frame, waktu mulai, memori dan frame lambat dibanding upstream. Selidiki p95 naik >5% atau frame lambat naik >1 poin persentase.
- [ ] Commit `git commit -m "feat: terapkan Miuix pada daftar dan percakapan Telegram"`.

### Task 4: Pencarian lokal Rust

**Files:** `rust/{Cargo.toml,Cargo.lock,src/lib.rs}`, `J/messenger/{LocalNameFilter,MessagesStorage}.java`, `J/ui/Adapters/DialogsSearchAdapter.java`, `TMessagesProj/build.gradle`, `tests/LocalNameFilterTest.java`.

**Interfaces:** `LocalNameFilter.match(String[] names, String[] terms): boolean[]` menerima nama yang sudah dinormalisasi Telegram per batch dalam urutan asli.

- [ ] Tulis `word_starts`: `assert_eq!(matches(&["ana", "dwi ana", "nana"], &["ana"]), [true,true,false])`. Bandingkan dengan jalur resmi untuk transliterasi, username, nama duplikat, kueri kosong dan emoji. Uji pergantian akun atau nomor kueri membuang hasil lama.
- [ ] Jalankan `cargo test --manifest-path rust/Cargo.toml`, pastikan tes gagal sebelum `matches` tersedia.
- [ ] Implementasikan `matches(names: &[&str], terms: &[&str]) -> Vec<bool>` dan JNI, hanya pada kandidat yang memenuhi syarat dalam `localSearch`. Gunakan jalur resmi jika JNI gagal atau sakelar uji mati. Pertahankan pencarian server/kontak, jeda dan sorting. Bangun via cargo-ndk untuk empat ABI.
- [ ] Jalankan tes Rust dan JVM `-Xcheck:jni`. Periksa keempat `.so` dalam APK. Bandingkan 50/200/600 nama dan waktu ketikan ke hasil termasuk biaya JNI. Default hanya aktif setelah hasil identik dan p95 lokal membaik ≥10% pada 600 tanpa regresi pada daftar lain.
- [ ] Commit `git commit -m "perf: uji penyaringan nama lokal melalui Rust JNI"`.

### Task 5: FCM mengikuti tgclient

**Files:** `J/messenger/{ApplicationLoader,GcmPushListenerService,PushListenerController,MessagesController,PushHealth}.java`, `tests/PushHealthTest.java`, `docs/verification.md`, `README.md`.

**Interfaces:** Gunakan `ApplicationLoader.getPushProvider()` dan `PushHealth.record(int account, Event event, long time)` untuk status tanpa konten rahasia. Pertahankan satu listener dan jalur pembukaan chat bawaan.

- [ ] Tulis `isolatedRegistration`: setelah `record(0, REGISTERED, 1)` pastikan `assert health.registered(0) && !health.registered(1)` dan setelah `health.clear(0)` pastikan `assert !health.registered(0)`. Periksa provider non-Google mengabaikan callback FCM dan tidak ada data mentah di log. Uji pengiriman ganda pada perangkat.
- [ ] Jalankan `javac -d build/test J/messenger/PushHealth.java tests/PushHealthTest.java` lalu `java -ea -cp build/test PushHealthTest` dengan JDK 21; pastikan gagal sebelum kelas tersedia.
- [ ] Gunakan FCM bawaan sebagai default. Pisahkan status layanan, izin, permintaan token, pendaftaran akun dan waktu push terakhir. Hapus log token dan payload di seluruh jalur penerimaan dan registrasi. Pertahankan fallback tanpa Play Services.
- [ ] Ulangi tes JVM, build dan uji kiriman Telegram dari perangkat kedua dengan konfigurasi pengirim terverifikasi. Uji foreground, latar belakang, proses dihentikan sistem, izin ditolak, bisu, token berubah, logout, dan dua akun. Satu notifikasi sesuai preferensi, ketuk membuka chat yang benar. Dokumentasikan hasil aktual, atribusi, kode sumber dan batas rilis. Tahan rilis jika FCM belum terbukti.
- [ ] Commit `git commit -m "feat: verifikasi jalur FCM dan status pendaftaran per akun"`.
