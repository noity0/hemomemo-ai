# ☪ Hemomemo AI - Apna Dimagh (v5.3.0, 100% Local)

**Apna AI, apne PC par.** Koi cloud AI nahi, koi AI-platform API nahi, koi
Ollama nahi, koi bahar ka LLM nahi. Hemomemo AI ka dimagh, yaad aur ilm sab
aap ke computer par rehte hain.

> ⚠️ GitHub ka green **Code → Download ZIP** button sirf source code (~15 MB)
> deta hai — **app nahi**. Poora app neeche diye gaye release assets se
> download karein. Is repo me koi fake/chhoti package ZIP nahi hai.

**Direct 7z download (2 parts, both required):**
https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.001
https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.002

[![Download 7z Ultra Part 1](https://img.shields.io/badge/DOWNLOAD-7z_Ultra_v5.3.0_Part_1-2ea44f?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.001)
[![Download 7z Ultra Part 2](https://img.shields.io/badge/DOWNLOAD-7z_Ultra_v5.3.0_Part_2-2ea44f?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.002)
[![Download WinRAR Part 1](https://img.shields.io/badge/DOWNLOAD-WinRAR_Part_1_v5.3.0-0969da?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.part1.rar)
[![Download WinRAR Part 2](https://img.shields.io/badge/DOWNLOAD-WinRAR_Part_2_v5.3.0-0969da?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.part2.rar)

### ⚠️ Kaun sa EXE main hai? (zaroor parhein)

- **Main app:** root folder ka **`Hemomemo-Ultra-People.exe`** — isi ko
  double-click karein. Yehi published People app aur package ka main entry
  point hai.
- **Standalone Brain build:** `dist\Hemomemo-Ultra-Brain.exe` — alag Brain
  build output hai, **main app nahi**. File mojood ho to delete na karein,
  lekin app chalane ke liye root wala `Hemomemo-Ultra-People.exe` hi use karein.

## Download v5.3.0 — do formats

| Format | Files | Kis ke liye |
|---|---|---|
| **7z Ultra** (recommended) | `HemomemoUltra-People-v5.3.0.7z.001` + `.7z.002` — **dono zaroori** | Sab se chhota download; 7-Zip se extract |
| **WinRAR** | `HemomemoUltra-People-v5.3.0.part1.rar` + `HemomemoUltra-People-v5.3.0.part2.rar` — **dono zaroori** | WinRAR users; 2-part download |

**7z Ultra direct links (dono parts):**
https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.001
https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.002

**WinRAR Part 1:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.part1.rar

**WinRAR Part 2:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.part2.rar

**Latest release:** https://github.com/noity0/hemomemo-ai/releases/latest

> **Repo me package kyun nahi?** GitHub repo me per-file limit 100 MB hai;
> poora app format ke hisaab se ~2.47–3.02 GiB ka hai. Is liye package **GitHub Releases** par rehta hai.
> Repo sirf source code + docs rakhta hai. `.zip`, `.7z` aur `.rar` files
> `.gitignore` me hain. Har naya package purane package ko replace karta hai
> (QANOON rule) — release par stale duplicate package nahi rehta.

---

## 🧰 Dono ZIP ko kaise extract karna hai?

Neeche dono formats ke step-by-step tareeqe hain. Dono me **wahi mukammal app**
hai — aap sirf ek format chunein.

### 7z Ultra (2 parts, recommended)

1. **Dono** files download karein: `HemomemoUltra-People-v5.3.0.7z.001`
   **aur** `.7z.002` (~2.47 GiB total).
2. Dono ko ek hi folder me rakhein, phir `.7z.001` par right-click →
   **7-Zip → Extract** (ya `7z x HemomemoUltra-People-v5.3.0.7z.001`).
   Extract size ~3.02 GB; kam az kam 10 GB free disk rakhein. WinRAR bhi 7z
   parts extract kar leta hai (tested).
3. `Hemomemo-Ultra-People.exe` double-click karein. Start bohat tez hai; local brain pehla message bhejne par load hota hai. SmartScreen par **More info → Run anyway**.
4. App Roman Urdu ya English samajhta hai. API server default **OFF** hai;
   API page par **Server ON** dabane par hi `127.0.0.1:8790` chalta hai.

### WinRAR (2 parts)

1. **Dono** files download karein: `part1.rar` **aur** `part2.rar`.
2. Dono ko **ek hi folder** me rakhein (misal `D:\Downloads\Hemomemo`).
3. Naam na badlein; `part2.rar` delete na karein.
4. `part1.rar` par **right-click** → **WinRAR → Extract to
   "HemomemoUltra-People\"**.
5. WinRAR khud `part2.rar` utha kar poora folder bana dega. Extract hone par
   `Hemomemo-Ultra-People.exe` milega.
6. Error **"part2.rar not found"** / **"archive is incomplete"** aaye to dono
   parts ek hi folder me nahi hain ya part2 adhoora hai — part2 dobara
   download karein.
7. WinRAR na ho to 7-Zip bhi `.rar` extract kar leta hai: `part1.rar` par
   right-click → **7-Zip → Extract**. WinRAR recommended hai.

### ⚡ One-click helper (dono parts khud download + extract)

Repo me `download-hemomemo.ps1` aur `DOWNLOAD-HEMOMEMO.bat` hain. Ye script
poochta hai: **1) 7z 2 parts** ya **2) WinRAR 2 parts**; phir download, SHA-256
verify aur extract khud karta hai. RAR mode me dono parts ek hi folder me
download hoti hain, phir sirf `part1.rar` extract hota hai — WinRAR/7-Zip
part2 khud utha kar combine kar deta hai.

```powershell
powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1
```

No installation, no administrator rights, no internet required. App Windows
startup entry, scheduled task ya hidden background server nahi banata.

## Package details

- Version: **v5.3.0**
- 7z Ultra: `HemomemoUltra-People-v5.3.0.7z.001` +
  `.7z.002` — dono zaroori, total ~2.47 GiB
- WinRAR: `HemomemoUltra-People-v5.3.0.part1.rar` +
  `HemomemoUltra-People-v5.3.0.part2.rar` — dono zaroori
- Extracted: **840 files / 82 folders**, ~3.02 GiB
- Main EXE: `Hemomemo-Ultra-People.exe` — 97,545,424 bytes
- Standalone Brain build: `dist\Hemomemo-Ultra-Brain.exe` — main app nahi
- Includes: `model\`, `knowledge\`, `digitalbrain\`, `data\`, `output\`,
  `security\`, `README.md`, `QANOON.md`, `OWNERSHIP.md`, `VERSION.txt`,
  `LICENSE`
- Exact archive/part bytes + SHA-256 **release page** par maujood hain.

## Naya - v5.3.0 (2026-12-08)

### 1. Final local brain ke sath rebuild

- Final checkpoint `model/checkpoints/hemomaster.npz`, validation loss **2.1513**,
  SHA-256 `6263ae95c4528dc8e4e45719c203f445269b7d377c56c0274f9dd2a3faa1ecf8`.
- Root People EXE aur standalone Brain EXE dono final model/data ke sath
  rebuild, re-test aur re-seal kiye gaye.
- Root EXE ab model/data ko andar duplicate nahi karta; package folders se
  load karta hai, is liye start bohat tez hai.
- API page par ab ek hi **Server ON/OFF** button hai (manual/ultra-light
  options hataye gaye). API, Linking, QANOON aur About sections me scrollbar,
  mouse-wheel aur touch-drag scrolling hai.

### 2. GitHub limit ke andar 2-part downloads

- GitHub ki 2 GiB per-asset limit ki wajah se package **exactly 2 7z parts**
  aur **2 RAR parts** me hai; har part 2 GiB se kam.
- Dono parts zaroori hain: sirf `.7z.001` ya `part1.rar` extract karein,
  tool part2 khud utha leta hai.
- Package: **840 files / 82 folders**, ~3.02 GiB extracted.

### 3. License, ownership aur privacy cleanup

- Exact residential address docs/site se hata diya gaya; `Karachi` aur
  `DJ Science College, Karachi` barqarar hain.
- `LICENSE-MIT` v5.2.0 aur us se pehle ke tamam MIT grants barqarar rakhta hai;
  proprietary HMHS license sirf future HMHS material par lagta hai.
- Third-party notices `THIRD_PARTY_LICENSES.md` aur `licenses\` me mojood hain.
- Anti-rebrand aur HMHS attribution wording project me barqarar hai.

### 4. v5.1.0 ke answer-system fixes shamil hain

- Char marhala answer path: recognize → understand → select/run flow → verify.
- Animated thinking bubble asli pipeline stages ke sath.
- Farewell alag intent hai, greeting nahi.
- Sirf verified answers learned memory me save hote hain; polluted pairs
  `data\quarantine\` me rakhe gaye hain (delete nahi kiye).
- Linking sirf app ke apne `digitalbrain\` folder tak.
- Pure Sunni Quran/Hadith knowledge only.
- Real local video generation; ffmpeg EXE ke andar embedded (alag
  `bin\ffmpeg.exe` ki zaroorat nahi).
- Coding requests fenced code blocks + Copy button.

## Verification

- `7z t HemomemoUltra-People-v5.3.0.7z.001` → **Everything is Ok**
- `rar t HemomemoUltra-People-v5.3.0.part1.rar` → **All OK**
- `--selftest-server` → exit code **0**
- `--selftest-ui` → exit code **0**
- `--selftest-video` → exit code **0**
- Main EXE SHA-256:
  `AC2252422F072EB2DF6753E6C0A8CEE4604EDEAE8E54F83718F49CCA9F5FAC09`
- Brain EXE SHA-256:
  `944DD3BCC75F1A1CE26A52DB2D35A05CD4F4B41D63AE6FBAAA035C8856F4EF48`

## QANOON (rules)

- 100% local brain and knowledge. No OpenAI, Anthropic, Gemini, Ollama or
  other AI-platform connection.
- No cloud AI and no hidden background service.
- Server OFF at startup; no Windows autostart is created.
- Sacred text is read-only; editing requests are refused.
- Answers are honest: jab local knowledge claim verify nahi kar sakti, app
  jhoot nahi bolti.
- Ek canonical package, do allowed formats (7z Ultra + WinRAR parts). Naya
  package verify hone ke baad purana package replace karta hai.

## Links

- Repository: https://github.com/noity0/hemomemo-ai
- Latest release: https://github.com/noity0/hemomemo-ai/releases/latest
- Website: https://hemomemo-ai.netlify.app/
- GitHub Pages: https://noity0.github.io/hemomemo-ai/

## Ownership

**Owner / Creator:** Hafiz Muhammed Huzaifa Shamim (HMHS)
**Fingerprint:** `HMHS-9865-76E6-8E7F`
**Owner details first recorded:** 8 November 2026 (commit `a3a778e`)
**License:** HMHS Proprietary License for future versions. v5.2.0 and earlier
were released under the MIT License; those grants remain in force.

HMHS owns its original code, architecture, Digital Brain, trained model
weights, original corpus selection, video engine, audio engine, design and
name. The package also contains third-party software and third-party
Quran/Hadith translations; those remain under their own licenses and are not
claimed as HMHS original work. See `THIRD_PARTY_LICENSES.md`, `licenses/` and
`knowledge/SOURCES.md`.

No one is allowed to copy, modify, rebrand, rename, resell, redistribute, or
remove the HMHS attribution from this software or its Digital Brain without
written permission from the owner. This applies to HMHS proprietary material
and does not restrict rights under the MIT License for v5.2.0 and earlier, or
rights under any third-party license.

Copying, editing, rebranding, repackaging or redistributing HMHS proprietary
material without written permission is prohibited. See `LICENSE`, `LICENSE-MIT`
and `OWNERSHIP.md`.
