# Antarmuka VGram

Acuan: [entinyGram Android, revisi a9b63e1](https://github.com/entinyGram/android/tree/a9b63e1a304b8b0fa27b47336cd738a74018672b). Hak cipta adaptasi sumber: [Oleksii Kulinich](../third_party/entinygram/LICENSE). VGram menggunakan nama dan ikon sendiri. [Rancangan](superpowers/specs/2026-12-26-vgram-ios-design.md) menjelaskan pilihan visual.

| Fitur | Acuan | Implementasi | Pemeriksaan otomatis |
|---|---|---|---|
| Pembaruan Beta #22 | Tema Telegram 13.4.6 | Theme, ThemeMigration | ThemeMigrationTest, test_theme |
| Kaca | liquid-glass-controls, ios-glass-customization, GlassGlareHelper | GlassSettingsActivity, IosGlass, LiquidGlassEffect, GlassCaptureSourceCanvas, StrokeDrawable | GlassValuesTest, test_glass |

Pratinjau pengaturan menggambarkan perubahan dengan Canvas agar tetap terlihat pada perangkat tanpa shader. Efek pada layar aplikasi mengikuti kemampuan perangkat dan mode hemat daya. Warna kaca mempertahankan sebagian lapisan tema pada nilai minimum.
