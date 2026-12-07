import os
import re

episodes = [
    ("01", "Kamar Nomor 4"),
    ("02", "Aturan Jam Malam"),
    ("03", "Suara dari Balik Dinding"),
    ("04", "Rekaman Suara Pertama"),
    ("05", "Jebakan Bang Raka"),
    ("06", "Alibi yang Runtuh"),
    ("07", "Kunci Gudang Bawah Tangga"),
    ("08", "Pengakuan Raka"),
    ("09", "Rahasia Arsip Lama"),
    ("10", "Pengkhianatan di Dalam Kos"),
    ("11", "Wajah Asli"),
    ("12", "Pintu Terakhir (TAMAT)"),
]

def check_exists(folder, prefix):
    if not os.path.exists(folder):
        return False
    for fname in os.listdir(folder):
        if fname.startswith(prefix) and not fname.endswith(".gitkeep"):
            return True
    return False

rows = []
for num, title in episodes:
    naskah = "✅ Selesai" if check_exists("01_NASKAH_DAN_PROMPT", f"PART_{num}") else "⬜ Belum"
    audio = "✅ Selesai" if check_exists("02_VOICEOVER_AUDIO", f"PART_{num}") else "⬜ Belum"
    visual = "✅ Selesai" if check_exists("03_VISUAL_CLIPS", f"PART_{num}") else "⬜ Belum"
    render = "✅ Selesai" if check_exists("04_FINAL_RENDER", f"PART_{num}") else "⬜ Belum"
    rows.append(f"| **Part {num}** | {title} | {naskah} | {audio} | {visual} | {render} |")

table_md = (
    "| Part | Judul Episode | Naskah & Prompt | Voiceover (Audio) | Visual Clips (AI) | Final Edit (10–15m) |\n"
    "| :--- | :--- | :---: | :---: | :---: | :---: |\n"
    + "\n".join(rows)
)

with open("README.md", "r", encoding="utf-8") as f:
    readme = f.read()

pattern = r"<!-- TRACKER_START -->.*?<!-- TRACKER_END -->"
replacement = f"<!-- TRACKER_START -->\n{table_md}\n<!-- TRACKER_END -->"
updated_readme = re.sub(pattern, replacement, readme, flags=re.DOTALL)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(updated_readme)

print("README.md synced successfully.")
