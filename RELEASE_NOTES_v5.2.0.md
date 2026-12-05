# Hemomemo Ultra-People v5.2.0 — 7z Ultra + WinRAR 2 Parts

**100% local Windows AI desktop app** by Hafiz Muhammed Huzaifa Shamim (HMHS).
Full app folder packaged: EXE + model checkpoints + knowledge + digitalbrain +
security + output videos.

## ⬇️ Direct 7z download (complete single file — recommended)

https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.7z

## Download — two formats

| Format | Files | Size |
|---|---|---|
| **7z Ultra** (recommended) | `HemomemoUltra-People-v5.2.0.7z` — 1 file | **2.11 GB** (2,114,421,676 bytes) |
| **WinRAR** | `HemomemoUltra-People-v5.2.0.part1.rar` + `HemomemoUltra-People-v5.2.0.part2.rar` — **both required** | Part 1: **1.57 GB** (1,572,864,000 bytes)<br>Part 2: **0.57 GB** (570,992,563 bytes)<br>Total: **2.14 GB** (2,143,856,563 bytes) |

**7z direct link:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.7z

**WinRAR Part 1:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part1.rar

**WinRAR Part 2:**
https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part2.rar

## Dono ZIP ko kaise extract karna hai?

### 7z Ultra (one file)

1. Download `HemomemoUltra-People-v5.2.0.7z` (one file, no joining).
2. Right-click → **7-Zip → Extract** (or `7z x HemomemoUltra-People-v5.2.0.7z`).
   WinRAR can also extract 7z (tested).
3. Open the extracted folder and run `Hemomemo-Ultra-People.exe`.
4. First start can take up to a minute. API server starts **OFF**.

Windows' built-in extractor does not open `.7z`; use free 7-Zip from
https://www.7-zip.org/.

### WinRAR (two parts)

1. Download **both** `part1.rar` and `part2.rar`.
2. Put both in the **same folder**; do not rename or delete part2.
3. Right-click `part1.rar` → **WinRAR → Extract to "HemomemoUltra-People\"**.
4. WinRAR reads part2 automatically and combines the package. Extract only
   part1; no manual joining.
5. 7-Zip can also extract the RAR parts (right-click part1 → 7-Zip → Extract).

### One-click helper

`download-hemomemo.ps1` / `DOWNLOAD-HEMOMEMO.bat` downloads the chosen format,
verifies SHA-256, and extracts. In WinRAR mode it downloads both parts into one
folder, then extracts only part1.

```powershell
powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1
```

## Package details

- Version: **v5.2.0**
- 7z Ultra: `HemomemoUltra-People-v5.2.0.7z` — **2,114,421,676 bytes**
  (**2.11 GB** download)
- WinRAR: `part1.rar` + `part2.rar` — **2,143,856,563 bytes**
  (**2.14 GB** total)
- Extracted: **906 files / 98 folders** —
  **2,677,987,868 bytes (2.49 GiB)**
- Main EXE: `Hemomemo-Ultra-People.exe` — **544,745,616 bytes (~520 MiB)**
- Contents: `model\` (checkpoints), `knowledge\`, `digitalbrain\`, `data\`,
  `output\` (generated videos), `security\integrity.json`, `README.md`,
  `QANOON.md`, `OWNERSHIP.md`, `VERSION.txt`, `LICENSE`
- No separate `bin\ffmpeg.exe`: the video engine uses ffmpeg embedded inside
  the EXE (with a local encoder fallback).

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

`7z t` should report **Everything is Ok**; `rar t` should report **All OK**.

## Verification performed

- 7z integrity: `7z t` → **Everything is Ok** (all files, CRCs checked).
- RAR integrity: `rar t` → **All OK** (both parts).
- Extracted from the uploaded archives: **906 files**, total bytes
  match the source folder **exactly**; no missing or mismatched files.
- Extracted EXE SHA-256:
  `F5DE75B0A3975AC659C8F6ECA7A1191134C3EA1E13D1F4A453DDCFCFBF4A0991`
  (byte-identical to the original build).
- `--selftest-server` → exit code **0**
- `--selftest-ui` → exit code **0**
- `--selftest-video` → exit code **0**
- Cross-extraction: WinRAR extracted the `.7z` successfully; 7-Zip extracted
  the RAR parts successfully.

## What's in v5.2.0

- Complete full-folder distribution — all runtime files, checkpoints,
  knowledge corpus, Digital Brain data, generated videos and build files.
- Version labels updated to **v5.2.0** across the package.
- Download center now offers **two formats**: one complete `.7z` file and
  WinRAR in **two parts**. Both contain the same app.
- New one-click helper downloads both RAR parts into one folder, verifies
  SHA-256, and extracts them without manual joining.
- README top now carries the direct GitHub link of the complete single 7z.
- Website: https://hemomemo-ai.netlify.app/
- GitHub Pages mirror: https://noity0.github.io/hemomemo-ai/

## Repo note

The GitHub repo contains **source code + docs + small helper scripts only**.
The 2 GB package cannot be committed to the repo (100 MB per-file limit), so
both formats live on **GitHub Releases**. The green **Code → Download ZIP**
button is source code only, not the app.

## System requirements

- Windows 7 / 8 / 10 / 11 (64-bit) — Windows 10/11 recommended
- ~7 GB free disk space (archive/parts + extracted folder + temporary space)
- No installation, no admin rights, no internet required
- API server starts OFF; only runs when you press **Server ON**

## Links

- Repository: https://github.com/noity0/hemomemo-ai
- All releases: https://github.com/noity0/hemomemo-ai/releases
- Website: https://hemomemo-ai.netlify.app/

---

*Version 5.2.0 — Windows. 100% local. No cloud AI, no external LLM, no
AI-platform API.*
