# Antarmuka VGram

Acuan: [entinyGram Android, revisi a9b63e1](https://github.com/entinyGram/android/tree/a9b63e1a304b8b0fa27b47336cd738a74018672b). Hak cipta adaptasi sumber: [Oleksii Kulinich](../third_party/entinygram/LICENSE). VGram menggunakan nama dan ikon sendiri. [Rancangan](superpowers/specs/2026-12-26-vgram-ios-design.md) menjelaskan pilihan visual.

| Fitur | Acuan | Implementasi | Pemeriksaan otomatis |
|---|---|---|---|
| Pembaruan Beta #22 | Tema Telegram 13.4.6 | Theme, ThemeMigration | ThemeMigrationTest, test_theme |
| Kaca | liquid-glass-controls, ios-glass-customization, GlassGlareHelper | GlassSettingsActivity, IosGlass, LiquidGlassEffect, GlassCaptureSourceCanvas, StrokeDrawable | GlassValuesTest, test_glass |
| Daftar chat | DialogCellIosHelper | DialogCell, HomeLayout | HomeLayoutTest, test_home |
| Tab bawah | MainTabsHelper | MainTabsActivity, MainTabsLayout, GlassTabView | HomeLayoutTest, PaletteTest, test_home |
| Header percakapan | centered-chat-header, auto-marquee, unread-back-badge, ios-chat-header-blur | ChatAvatarContainer, ActionBar, ChatActivityFadeView, UnreadBackBadge | HeaderModeTest, ConversationLayoutTest, test_conversation |
| Kolom tulis dan rekaman | ios-input-bar, IosRecordingGlass, IosSlowModePill | ChatActivityEnterView, ChatInputViewsContainer | ConversationLayoutTest, test_conversation |
| Posisi tombol | IosInputLayout | IosInputGlass, IosInputLayout, ChatActivityEnterView | IosInputLayoutTest, test_conversation |
| Menu pesan | ios-message-menu, ios-menu-gesture | ChatActivity, ChatMessageCell, IosMessageMenu, ScrimOptions | MenuGestureTest, test_message_menu |

Pratinjau pengaturan menggambarkan perubahan dengan Canvas agar tetap terlihat pada perangkat tanpa shader. Efek pada layar aplikasi mengikuti kemampuan perangkat dan mode hemat daya. Warna kaca mempertahankan sebagian lapisan tema pada nilai minimum.

Tekan lama sebuah pesan, lalu lepaskan untuk membuka kartu. Ketuk aksi atau geser di antara baris aksi dan lepaskan. Gunakan **Pilih** untuk menandai beberapa pesan. VGram memakai izin, reaksi dan konfirmasi penghapusan Telegram.

Nama modul internal `:miuix-ui` tetap dipakai untuk helper Kotlin dan pengujian. Profil mengikuti Telegram 13.4.6. Lihat [pemeriksaan perangkat](verification.md) untuk membedakan cakupan tes dari hasil penggunaan langsung.

## Bukti Actions

Run [52066162261](https://github.com/fuckyoustan/VGram/actions/runs/52066162261) pada commit `9a174af5e7dda6c7e6e0a4eb568b1ac51fd2324e` meluluskan 44 tes Python, tes JVM, Rust dan JNI, tes unit helper Kotlin, perakitan modul helper serta kompilasi Java Telegram. Pemeriksaan urutan JNI juga lulus.

Setelah review menemukan tab dinonaktifkan tepat saat mencapai faktor tampak 1, tes regresi gagal terlebih dahulu pada run [52070484018](https://github.com/fuckyoustan/VGram/actions/runs/52070484018). Perbaikan `factor >= 1f` lulus pada run [52070657691](https://github.com/fuckyoustan/VGram/actions/runs/52070657691): 45 tes Python, JVM, Rust/JNI, helper Kotlin, perakitan helper dan kompilasi Java Telegram. Pemeriksaan urutan JNI juga lulus. Run verifikasi melewati distribusi dan tidak membuat APK.

Pemeriksaan perangkat pada `docs/verification.md` tetap diperlukan untuk TalkBack, RTL, teks 200%, gestur, performa, instalasi baru dan pembaruan dari Beta #22.
