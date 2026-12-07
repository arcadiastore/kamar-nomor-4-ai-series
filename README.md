# 🎬 KAMAR NOMOR 4 — AI Drama Series Production Pipeline (12 Part Tamat)

Repositori terpusat (*Single Source of Truth*) dengan **Sinkronisasi Otomatis GitHub Actions** dan **Protokol Anti-Bentrok Lintas AI** untuk memproduksi drama berseri AI berdurasi **10–15 menit per Part**.

## 🛡️ Sistem Anti-Bentrok & Auto-Sync (Wajib Dibaca)
1. **Auto-Sync Status di GitHub:** Setiap kali Anda mengunggah file naskah baru ke `01_NASKAH_DAN_PROMPT/` (misal: `PART_02_SCRIPT_AND_PROMPTS.md`) atau hasil render ke `04_FINAL_RENDER/`, **GitHub Actions otomatis memperbarui tabel tracker di bawah ini**.
2. **Anti-Bentrok Antar AI (`AI_HANDOFF_LOG.md`):** Sebelum meminta AI mana pun (Gemini, Claude, ChatGPT) melanjutkan episode, **selalu lampirkan `AI_HANDOFF_LOG.md` dan `AI_PRODUCTION_BLUEPRINT.md`**. AI wajib membaca status `LOCKED` agar tidak mengulang episode yang sudah jadi dan menyambung tepat dari *cliffhanger* terakhir.

## 📂 Struktur Folder Proyek
```text
kamar-nomor-4-ai-series/
├── .github/workflows/
│   ├── auto-sync-tracker.yml                 # Bot GitHub otomatis update README saat ada file baru
│   └── sync_status.py                        # Skrip pemindai progres file
├── README.md                                 # Dashboard utama & Production Tracker (Auto-Updated)
├── AI_HANDOFF_LOG.md                         # Log serah terima & pengunci episode antar AI (Anti-Bentrok)
├── AI_PRODUCTION_BLUEPRINT.md                # Master Series Bible (3-Layer Face Lock, Lokasi, Alur 12 Part)
├── 00_BIBLE_KARAKTER/
│   ├── MASTER_FACE_GENERATION_PROMPTS.md     # Prompt khusus untuk 5 gambar referensi wajah utama
│   └── faces/                                # Simpan 5 gambar *_master.png di sini
├── 01_NASKAH_DAN_PROMPT/
│   └── PART_01_SCRIPT_AND_PROMPTS.md         # [LOCKED] Naskah lengkap & prompt Part 1
├── 02_VOICEOVER_AUDIO/                       # Output audio TTS (beri awalan nama PART_01_..., PART_02_...)
├── 03_VISUAL_CLIPS/                          # Output klip video AI (beri awalan nama PART_01_..., PART_02_...)
└── 04_FINAL_RENDER/                          # Video final 10–15 menit (beri awalan nama PART_01_..., PART_02_...)
```

## 📋 Prompt Perintah Standar untuk AI Lain (Copy-Paste)
Saat ingin melanjutkan ke episode berikutnya di AI mana pun, unggah `AI_HANDOFF_LOG.md` dan `AI_PRODUCTION_BLUEPRINT.md`, lalu kirim perintah ini:
> *"Baca `AI_HANDOFF_LOG.md` dan `AI_PRODUCTION_BLUEPRINT.md`. Kerjakan HANYA episode berikutnya yang masih berstatus OPEN. Buat file naskah & prompt lengkap (Babak 1–4, target 10–15 menit) dengan mematuhi 3-Layer Face Lock, Modular Wardrobe, dan kontinuitas terakhir. Setelah selesai, berikan juga pembaruan isi `AI_HANDOFF_LOG.md` untuk mengunci episode ini."*

---

## 📊 Production Log & Progress Tracker (Auto-Synced)

<!-- TRACKER_START -->
| Part | Judul Episode | Naskah & Prompt | Voiceover (Audio) | Visual Clips (AI) | Final Edit (10–15m) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Part 01** | Kamar Nomor 4 | ✅ Selesai | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 02** | Aturan Jam Malam | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 03** | Suara dari Balik Dinding | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 04** | Rekaman Suara Pertama | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 05** | Jebakan Bang Raka | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 06** | Alibi yang Runtuh | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 07** | Kunci Gudang Bawah Tangga | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 08** | Pengakuan Raka | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 09** | Rahasia Arsip Lama | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 10** | Pengkhianatan di Dalam Kos | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 11** | Wajah Asli | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
| **Part 12** | Pintu Terakhir (TAMAT) | ⬜ Belum | ⬜ Belum | ⬜ Belum | ⬜ Belum |
<!-- TRACKER_END -->
