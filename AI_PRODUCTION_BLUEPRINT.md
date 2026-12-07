# MASTER SERIES BIBLE: "KAMAR NOMOR 4" (12 PART TAMAT)
> **Instruksi untuk AI Assistant:** Baca seluruh dokumen ini sebagai **Single Source of Truth**. Dilarang mengubah nama, usia, voice ID, struktur lokasi, maupun parameter pengunci wajah (`FACE_LOCK_PROMPT`, `MASTER_FACE_REF`, dan `SEED_ID`) di bawah ini dari Part 1 hingga Part 12.

---

## 0. PROTOKOL PENGUNCIAN WAJAH (3-LAYER FACE LOCK)
Agar wajah karakter **tidak berubah** saat di-generate ulang di ratusan adegan:
1. **Layer 1 — Master Reference Image (`MASTER_FACE_REF`):** Sebelum masuk ke Part 1, generate 1 gambar potret wajah netral (pencahayaan studio datar, latar abu-abu terang, menghadap depan & sudut 3/4) untuk setiap karakter. Simpan file gambar tersebut di folder `00_BIBLE_KARAKTER/faces/`. Setiap kali membuat visual adegan, **lampirkan file gambar referensi ini** pada fitur *Character Reference / Image Reference / `@handle`*.
2. **Layer 2 — Micro-Feature Text Lock (`FACE_LOCK_PROMPT`):** Setiap prompt visual wajib menyertakan deskripsi anatomi wajah spesifik (bentuk rahang, mata, hidung, tanda lahir/bekas luka kecil) yang tidak boleh diubah.
3. **Layer 3 — Seed & Weight Lock (`SEED_ID`):** Gunakan parameter `SEED_ID` dan bobot referensi wajah maksimal (`cref weight: 100` / `identity lock: high`) pada setiap generasi gambar/video.

---

## 1. PROFIL PERMANEN KARAKTER & FACE LOCK

### 1.1 DIMAS PRATAMA (Protagonis — Mahasiswa Baru)
* **Usia & Peran:** 20 tahun, mahasiswa arsitektur semester 3, perantau dari luar kota, teliti dan skeptis.
* **Voice ID (ElevenLabs/TTS):** `VOICE_DIMAS_01` *(Pria muda Indonesia, nada tenang, artikulasi jelas, kecepatan 1.0x, stability 75%)*.
* **Master Face File:** `00_BIBLE_KARAKTER/faces/dimas_master.png` | **Seed ID:** `48291044`
* **FACE_LOCK_PROMPT (Wajib disalin utuh):**
  > `20-year-old Indonesian man, oval face with defined jawline, dark brown almond-shaped eyes with thin lower eyelids, straight medium-width nose, subtle small mole 1cm below left earlobe, neat short black hair with natural side part slightly falling on forehead, light-medium warm olive skin tone, natural skin texture`
* **Modular Wardrobe (Pilih sesuai konteks adegan):**
  * `[DIMAS_KOS_SIANG]`: `wearing a plain faded navy cotton t-shirt and dark grey knee-length chino shorts`
  * `[DIMAS_KAMPUS]`: `wearing an unbuttoned light-blue oxford shirt over a white crew-neck tee, dark denim jeans, carrying a worn black canvas backpack`
  * `[DIMAS_MALAM_INVESTIGASI]`: `wearing a dark charcoal zip-up hoodie over a black t-shirt and black sweatpants`

---

### 1.2 PAK HENDRA (Pemilik Kos — Misterius & Tertutup)
* **Usia & Peran:** 58 tahun, pemilik kosan tua, mantan pegawai arsip kota, sopan namun menyimpan rahasia besar.
* **Voice ID (ElevenLabs/TTS):** `VOICE_HENDRA_02` *(Pria tua Indonesia, suara berat/bariton, tempo agak lambat, sedikit serak berwibawa)*.
* **Master Face File:** `00_BIBLE_KARAKTER/faces/hendra_master.png` | **Seed ID:** `77319022`
* **FACE_LOCK_PROMPT (Wajib disalin utuh):**
  > `58-year-old Indonesian man, square weathered face with deep nasolabial folds and forehead wrinkles, salt-and-pepper hair combed neatly backward, thick greying eyebrows, tired dark eyes behind thin silver-rimmed rectangular glasses, neatly trimmed grey mustache, medium-tan skin`
* **Modular Wardrobe (Pilih sesuai konteks adegan):**
  * `[HENDRA_HARIAN]`: `wearing a dark brown classic Javanese batik short-sleeve shirt and black tailored trousers`
  * `[HENDRA_MALAM]`: `wearing a beige knitted cardigan over a white undershirt and dark sarong`

---

### 1.3 NADIA LARASATI (Penghuni Kamar Nomor 2 — Mahasiswi Kedokteran)
* **Usia & Peran:** 22 tahun, mahasiswi koas, cerdas, awalnya dingin namun menjadi rekan investigasi Dimas.
* **Voice ID (ElevenLabs/TTS):** `VOICE_NADIA_03` *(Wanita muda Indonesia, suara tegas, cerdas, intonasi cepat saat panik, tenang saat menganalisis)*.
* **Master Face File:** `00_BIBLE_KARAKTER/faces/nadia_master.png` | **Seed ID:** `19504811`
* **FACE_LOCK_PROMPT (Wajib disalin utuh):**
  > `22-year-old Indonesian woman, heart-shaped face with soft chin, expressive dark round eyes, thin arched eyebrows, small straight nose, shoulder-length straight jet-black hair tucked behind ears, fair-warm Indonesian skin tone, minimal natural look without heavy makeup`
* **Modular Wardrobe (Pilih sesuai konteks adegan):**
  * `[NADIA_KAMPUS]`: `wearing a neat cream long-sleeve blouse, dark navy trousers, and a stethoscope lanyard inside her tote bag`
  * `[NADIA_KOS_MALAM]`: `wearing an oversized sage-green long-sleeve cotton pajama top with hair tied in a messy low bun`

---

### 1.4 BANG RAKA (Penghuni Kamar Nomor 1 — Pekerja Shift Malam)
* **Usia & Peran:** 27 tahun, teknisi jaringan/kurir malam, pendiam, sering pulang dini hari, menjadi tersangka utama di awal cerita.
* **Voice ID (ElevenLabs/TTS):** `VOICE_RAKA_04` *(Pria dewasa Indonesia, suara agak serak, nada datar/defensif, kalimat pendek-pendek)*.
* **Master Face File:** `00_BIBLE_KARAKTER/faces/raka_master.png` | **Seed ID:** `60482195`
* **FACE_LOCK_PROMPT (Wajib disalin utuh):**
  > `27-year-old Indonesian man, angular gaunt face with sharp cheekbones, faint 2cm diagonal scar on right eyebrow, dark under-eye circles, messy slightly wavy black hair, light stubble on chin, tanned skin`
* **Modular Wardrobe (Pilih sesuai konteks adegan):**
  * `[RAKA_KERJA]`: `wearing a worn black windbreaker jacket with reflective stripes, dark cargo pants, and black utility boots`
  * `[RAKA_KOS]`: `wearing a sleeveless dark grey tank top and black basketball shorts`

---

### 1.5 ARYA (Penyewa Lama Kamar Nomor 4 — Muncul di Kilas Balik & Rekaman)
* **Usia & Peran:** 21 tahun, jurnalis kampus yang menghilang tanpa jejak 6 bulan sebelum Dimas masuk.
* **Voice ID (ElevenLabs/TTS):** `VOICE_ARYA_05` *(Pria muda Indonesia, nada gelisah, berbisik tegang dalam rekaman/flashback)*.
* **Master Face File:** `00_BIBLE_KARAKTER/faces/arya_master.png` | **Seed ID:** `91028374`
* **FACE_LOCK_PROMPT (Wajib disalin utuh):**
  > `21-year-old Indonesian man, thin narrow face, round black-framed glasses, slightly messy curly-top black hair, anxious wide dark eyes, pale warm olive skin`
* **Modular Wardrobe:**
  * `[ARYA_FLASHBACK]`: `wearing a mustard-yellow flannel plaid shirt over a grey t-shirt, holding a small black digital voice recorder`

---

## 2. PETA LOKASI TETAP (ENVIRONMENT LOCK)
Gunakan tag lokasi ini secara utuh agar arsitektur bangunan kosan tidak berubah antar adegan:
* `[LOC_KAMAR_DIMAS]`: `Inside Room 4 of an old 1990s Indonesian boarding house, peeling off-white plaster walls, single wooden bed with blue checkered sheet in the corner, worn teakwood study desk against the wall, one barred wooden window overlooking a dark alley, warm dim tungsten ceiling bulb, realistic cinematic lighting, 35mm lens.`
* `[LOC_LORONG_KOS]`: `Narrow dimly lit corridor of an old Indonesian boarding house, weathered cream walls, four dark brown wooden doors numbered 1 to 4 with brass plates, vintage patterned ceramic floor tiles, single flickering fluorescent tube light on the ceiling, moody shadows.`
* `[LOC_DAPUR_TERAS]`: `Open-air communal kitchen and back terrace of an old Indonesian boarding house, concrete sink, two-burner gas stove, plastic chairs, potted ferns, damp concrete floor, overcast natural daylight or dim porch light at night.`
* `[LOC_DEPAN_KOS]`: `Exterior front facade of a two-story vintage Indonesian boarding house at night, rusted iron gate, mossy concrete pillars, wooden terrace, warm yellow porch lamp illuminating light drizzle, quiet narrow residential street.`

---

## 3. STRUKTUR ALUR CERITA LENGKAP (12 PART TAMAT)
* **Part 1 — Kamar Nomor 4:** Dimas pindah ke Kamar 4 karena harga sewa sangat murah. Malam pertama, ia menemukan buku catatan tersembunyi di balik papan kayu meja belajar milik Arya (penyewa sebelumnya) berisi peringatan: *"Jangan percaya siapa pun di lantai ini setelah jam 11 malam."*
* **Part 2 — Aturan Jam Malam:** Dimas mulai mengamati penghuni lain. Ia melihat Bang Raka pulang pukul 02.00 dini hari membawa tas berat berlumuran lumpur, sementara Pak Hendra selalu mengunci gudang bawah tangga setiap malam.
* **Part 3 — Suara dari Balik Dinding:** Dimas mendengar ketukan berpola Morse dari dinding yang berbatasan dengan gudang bawah tangga. Ia berkenalan dengan Nadia (Kamar 2) yang ternyata juga curiga karena menemukan resep obat penenang milik Arya di tempat sampah.
* **Part 4 — Rekaman Suara Pertama:** Dimas dan Nadia bekerja sama membuka laci meja yang terkunci dan menemukan *voice recorder* milik Arya. Rekaman pertama mengungkap bahwa Arya sedang menyelidiki kematian penghuni kos 10 tahun lalu.
* **Part 5 — Jebakan Bang Raka:** Dimas menyelinap mengikuti Raka di malam hari hingga ke sebuah bangunan terbengkalai, namun ia ketahuan. Raka mengonfrontasi Dimas dan memperingatkannya untuk berhenti mencari Arya jika ingin selamat.
* **Part 6 — Alibi yang Runtuh:** Nadia memeriksa catatan medis kampus dan menemukan fakta mengejutkan: Arya tidak pernah mengajukan cuti kuliah, melainkan surat cutinya dipalsukan dengan tanda tangan yang mirip tulisan Pak Hendra.
* **Part 7 — Kunci Gudang Bawah Tangga:** Saat Pak Hendra pergi keluar kota selama satu malam, Dimas dan Nadia berhasil menduplikasi kunci gudang. Di dalamnya mereka menemukan koper milik Arya yang masih utuh—artinya Arya tidak pernah pergi meninggalkan kos.
* **Part 8 — Pengakuan Raka:** Raka memergoki Dimas dan Nadia di gudang. Bukannya menyerang, Raka akhirnya mengaku bahwa ia sebenarnya adalah kakak sepupu Arya yang menyamar tinggal di kos itu untuk menyelidiki hilangnya Arya.
* **Part 9 — Rahasia Arsip Lama:** Dimas, Nadia, dan Raka menggabungkan bukti. Mereka menemukan kliping koran lama di koper Arya tentang kasus penggelapan dana pembebasan lahan 10 tahun lalu yang melibatkan Pak Hendra dan ayah salah satu penghuni kos.
* **Part 10 — Pengkhianatan di Dalam Kos:** Saat bersiap melapor ke polisi, rekaman suara Arya yang terakhir berhasil dipulihkan. Suara Arya menyebut nama orang yang menjebaknya di malam ia menghilang—dan orang itu bukanlah Pak Hendra, melainkan Nadia.
* **Part 11 — Wajah Asli:** Konfrontasi tegang di ruang tengah kosan. Nadia mengakui bahwa ayahnya adalah rekan bisnis Pak Hendra yang dipenjara 10 tahun lalu, dan ia datang untuk mengambil dokumen bukti dari Arya agar nama keluarganya bersih—namun terjadi kecelakaan yang membuat Arya terkurung di ruang bawah tanah tersembunyi.
* **Part 12 — Pintu Terakhir (TAMAT):** Pak Hendra tiba lebih awal dan membongkar rahasia terakhir di balik ruang arsip bawah tanah. Arya ditemukan dalam kondisi lemah namun selamat. Polisi tiba mengamankan pelaku, rahasia Kamar Nomor 4 ditutup selamanya, dan Dimas berkemas meninggalkan kosan saat matahari terbit.

---

## 4. FORMAT TABEL PRODUKSI (WAJIB DIPATUHI AI LAIN)
Saat diminta menulis naskah per babak (Babak 1–4 per Part, total ±1.800–2.200 kata per Part untuk durasi 10–15 menit), AI wajib menggunakan format tabel ini:

| Scene | Durasi | Karakter & Wardrobe | Voiceover / Dialog (ID) | Master Image/Video Prompt (EN — Wajib Gabungkan FACE_LOCK + WARDROBE + LOC + SEED) |
| :--- | :--- | :--- | :--- | :--- |
| `S01` | `00:00 - 00:15` | Dimas `[DIMAS_KAMPUS]` | *(VO Dimas)*: "Harga sewa kamar ini setengah dari harga pasar. Seharusnya sejak awal aku curiga..." | `[Ref: dimas_master.png] Cinematic medium shot of 20-year-old Indonesian man... [FACE_LOCK_DIMAS + WARDROBE + LOC + SEED]` |
