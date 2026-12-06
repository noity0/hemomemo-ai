# ☪ Hemomemo AI - Apna Dimagh (v5.2.0, 100% Local)

**Last updated:** 2026-12-06

**Apna AI, apne PC par.** Koi cloud AI nahi, koi AI-platform API nahi, koi
Ollama nahi, koi bahar ka LLM nahi. Hemomemo AI ka dimagh, yaad aur ilm sab
aap ke computer par rehte hain.

> 🚨 **ZAROORI — Proper app sirf ZIP/7z/RAR package se milega**
>
> GitHub ka green **Code → Download ZIP** button **app NAHI deta**. Wo sirf
> source code (~15 MB) hai — usme `Hemomemo-Ultra-People.exe`, model
> checkpoints, knowledge aur digital brain **kuch bhi nahi** hota.
> **Mukammal (proper) app sirf neeche diye gaye release packages se milta
> hai.** Is repo me koi chhoti ya fake package ZIP nahi hai.

| Kahan se download karein? | Size | Kya milta hai |
|---|---|---|
| ❌ Green **Code → Download ZIP** | ~15 MB | Sirf source code — **app nahi** |
| ✅ **Release `.7z`** (recommended) | 2.11 GB | **Poora app**: EXE + model + knowledge + digital brain |
| ✅ **Release `.rar`** (2 parts) | 2.14 GB | **Poora app**: EXE + model + knowledge + digital brain |

**Direct 7z download (complete single file):**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.7z

[![Download 7z Ultra](https://img.shields.io/badge/DOWNLOAD-7z_Ultra_v5.2.0-2ea44f?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.7z)
[![Download WinRAR Part 1](https://img.shields.io/badge/DOWNLOAD-WinRAR_Part_1_v5.2.0-0969da?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part1.rar)
[![Download WinRAR Part 2](https://img.shields.io/badge/DOWNLOAD-WinRAR_Part_2_v5.2.0-0969da?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part2.rar)

## Download v5.2.0 — do formats

| Format | Files | Size | Kis ke liye |
|---|---|---|---|
| **7z Ultra** (recommended) | `HemomemoUltra-People-v5.2.0.7z` — 1 file | **2,114,421,676 bytes** (2.11 GB) | Sab se chhota download; 7-Zip se extract |
| **WinRAR** | `HemomemoUltra-People-v5.2.0.part1.rar` + `HemomemoUltra-People-v5.2.0.part2.rar` — **dono zaroori** | Part 1: **1,572,864,000 bytes** (1.57 GB)<br>Part 2: **570,992,563 bytes** (0.57 GB)<br>Total: **2,143,856,563 bytes** (2.14 GB) | WinRAR users; 2-part download |

**7z Ultra direct link:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.7z

**WinRAR Part 1:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part1.rar

**WinRAR Part 2:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part2.rar

**Dono RAR parts ek saath (one click):** site se
[DOWNLOAD-HEMOMEMO.bat](https://hemomemo-ai.netlify.app/DOWNLOAD-HEMOMEMO.bat)
download karein — script dono parts ek hi folder me download karti hai, SHA-256
verify karti hai aur phir extract kar deti hai (koi manual joining nahi).

**Latest release:** https://github.com/noity0/hemomemo-ai/releases/latest

> **Repo me package kyun nahi?** GitHub repo me per-file limit 100 MB hai;
> poora app ~2 GB ka hai. Is liye package **GitHub Releases** par rehta hai.
> Repo sirf source code + docs rakhta hai. `.zip`, `.7z` aur `.rar` files
> `.gitignore` me hain. Dono RAR parts bhi release assets hain — 100 MB
> per-file limit ki wajah se repo me commit nahi ho sakte; helper script unhe
> khud download karta hai. Har naya package purane package ko replace karta
> hai (QANOON rule) — release par stale duplicate package nahi rehta.

---

## 🧰 Dono ZIP ko kaise extract karna hai?

Neeche dono formats ke step-by-step tareeqe hain. Dono me **wahi mukammal app**
hai — aap sirf ek format chunein.

### 7z Ultra (1 file, recommended)

1. `HemomemoUltra-People-v5.2.0.7z` download karein (~2 GB, ek hi file).
2. `.7z` par right-click → **7-Zip → Extract** (ya
   `7z x HemomemoUltra-People-v5.2.0.7z`). Extract size ~2.49 GB; kam az kam
   7 GB free disk rakhein. WinRAR bhi 7z extract kar leta hai (tested).
3. `Hemomemo-Ultra-People.exe` double-click karein. Pehla start ek minute tak
   le sakta hai. SmartScreen par **More info → Run anyway**.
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
poochta hai: **1) 7z single** ya **2) WinRAR 2 parts**; phir download, SHA-256
verify aur extract khud karta hai. RAR mode me dono parts ek hi folder me
download hoti hain, phir sirf `part1.rar` extract hota hai — WinRAR/7-Zip
part2 khud utha kar combine kar deta hai.

```powershell
powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1
```

No installation, no administrator rights, no internet required. App Windows
startup entry, scheduled task ya hidden background server nahi banata.

## Package details

- Version: **v5.2.0**
- 7z Ultra: `HemomemoUltra-People-v5.2.0.7z` — single file, ~2 GB
- WinRAR: `HemomemoUltra-People-v5.2.0.part1.rar` +
  `HemomemoUltra-People-v5.2.0.part2.rar` — dono zaroori
- Extracted: **906 files / 98 folders**, ~2.49 GiB
- Main EXE: `Hemomemo-Ultra-People.exe` — 544,745,616 bytes
- Includes: `model\`, `knowledge\`, `digitalbrain\`, `data\`, `output\`,
  `security\`, `README.md`, `QANOON.md`, `OWNERSHIP.md`, `VERSION.txt`,
  `LICENSE`
- Exact archive/part bytes neeche SHA-256 table me hain; machine-readable
  checksums repo ki `SHA256SUMS-v5.2.0.txt` me bhi hain.

## SHA-256 checksums

| File | SHA-256 |
|---|---|
| `HemomemoUltra-People-v5.2.0.7z` | `DA9C31C8B23F86D1F78FD648F89572A4E1A72DCD9CC532B511E7CD966348F72F` |
| `HemomemoUltra-People-v5.2.0.part1.rar` | `206C749AFDB97192885FF4DABC5BCE39C64674448D3454EE1EF3DB1DCE94C364` |
| `HemomemoUltra-People-v5.2.0.part2.rar` | `E76CF0C95630CF44095D3B5814246D6058945C7599E59601C19628D58A075F7A` |
| `Hemomemo-Ultra-People.exe` | `F5DE75B0A3975AC659C8F6ECA7A1191134C3EA1E13D1F4A453DDCFCFBF4A0991` |

Verify after download (PowerShell):

```powershell
Get-FileHash .\HemomemoUltra-People-v5.2.0.7z -Algorithm SHA256
7z t .\HemomemoUltra-People-v5.2.0.7z

Get-FileHash .\HemomemoUltra-People-v5.2.0.part1.rar -Algorithm SHA256
Get-FileHash .\HemomemoUltra-People-v5.2.0.part2.rar -Algorithm SHA256
rar t .\HemomemoUltra-People-v5.2.0.part1.rar
```

`7z t` → **Everything is Ok**, `rar t` → **All OK** aana chahiye.

## Naya - v5.2.0 (2026-12-05)

### 1. Do official package formats

- **7z Ultra** — ek `.7z` file, sab se chhota download.
- **WinRAR** — do `.rar` parts; dono parts zaroori hain, WinRAR khud jodta hai.

Dono formats me **wahi mukammal app folder** hai (906 files / 98 folders).
Naya package verify hone ke baad purana package release se hata diya jata hai.

### 2. Version + docs consistency

`VERSION.txt`, `QANOON.md`, READMEs, site aur release notes sab **v5.2.0**
hain. Extraction steps, part handling, checksums aur disk-space requirements
saaf likhe gaye hain.

### 3. v5.1.0 ke answer-system fixes shamil hain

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

- `7z t HemomemoUltra-People-v5.2.0.7z` → **Everything is Ok**
- `rar t HemomemoUltra-People-v5.2.0.part1.rar` → **All OK**
- End-to-end extraction tests: 7z → 7-Zip **aur** WinRAR dono se
  **906/906 files, 0 mismatch**; RAR parts → WinRAR **aur** 7-Zip dono se
  **906/906 files, 0 mismatch** (extracted bytes source ke saath exact)
- `--selftest-server` → exit code **0**
- `--selftest-ui` → exit code **0**
- `--selftest-video` → exit code **0**
- EXE SHA-256:
  `F5DE75B0A3975AC659C8F6ECA7A1191134C3EA1E13D1F4A453DDCFCFBF4A0991`
  (original build se byte-identical)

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
**License:** HMHS Proprietary License - All Rights Reserved.

Copying, editing, rebranding, repackaging or redistributing the app, its
Digital Brain, model weights, knowledge corpus or branding without written
permission is prohibited. See `LICENSE` and `OWNERSHIP.md`.
