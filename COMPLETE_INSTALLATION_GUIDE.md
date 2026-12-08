# Hemomemo Ultra-People v5.3.0 - Complete Installation Guide

## Package formats

The complete app is published in **two official formats**. Both contain the
same app folder (840 files / 82 folders, ~3.02 GiB extracted). Choose one.

| Format | Files | Download |
|---|---|---|
| **7z Ultra** (recommended) | `HemomemoUltra-People-v5.3.0.7z.001` + `.7z.002` — **both required** | [Part 1](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.001) · [Part 2](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.7z.002) |
| **WinRAR** | `HemomemoUltra-People-v5.3.0.part1.rar` + `HemomemoUltra-People-v5.3.0.part2.rar` — **both required** | [Part 1](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.part1.rar) · [Part 2](https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people/HemomemoUltra-People-v5.3.0.part2.rar) |

- **Main EXE:** `Hemomemo-Ultra-People.exe` (97,545,424 bytes)
- **Standalone Brain build:** `dist\Hemomemo-Ultra-Brain.exe` — not the main app
- **Extracted size:** ~3.02 GiB (exact bytes on the release page)
- **Release page:** https://github.com/noity0/hemomemo-ai/releases/tag/v5.3.0-people

> GitHub's green **Code → Download ZIP** button downloads source code only,
> not the app. The app package is on GitHub Releases because the repo has a
> 100 MB per-file limit.

## Install with 7z Ultra (two parts)

1. Download **both** `HemomemoUltra-People-v5.3.0.7z.001` and `.7z.002`
   (~2.47 GiB total).
2. Put both parts in the **same folder**. Do not rename or delete part2.
3. Install free 7-Zip from https://www.7-zip.org/ if needed.
4. Right-click `.7z.001` → **7-Zip → Extract** to a folder such as
   `D:\HemomemoUltra-People`. 7-Zip reads part2 automatically.
5. Open the extracted folder and double-click `Hemomemo-Ultra-People.exe`.
6. Start is fast; the local brain loads when you send your first message. If SmartScreen appears, choose
   **More info → Run anyway**.

WinRAR can also extract the 7z parts (tested): open `.7z.001` in WinRAR and
choose **Extract To**.

## Install with WinRAR (two parts)

1. Download **both** `part1.rar` and `part2.rar`.
2. Put both files in the **same folder** (e.g. `D:\Downloads\Hemomemo`).
3. Do not rename them and do not delete `part2.rar`.
4. Right-click `part1.rar` → **WinRAR → Extract to "HemomemoUltra-People\"**.
5. WinRAR reads `part2.rar` automatically and combines the parts; no manual
   joining is needed. Extract only part1.
6. If you see **"part2.rar not found"** or **"archive is incomplete"**, the
   parts are not in one folder or part2 is incomplete — download part2 again.
7. 7-Zip can also extract the RAR parts: right-click `part1.rar` →
   **7-Zip → Extract**. WinRAR is recommended.

## One-click helper

`download-hemomemo.ps1` and `DOWNLOAD-HEMOMEMO.bat` are included. The script
asks for 7z (2 parts) or WinRAR (2 parts), downloads both official release
assets into one folder, verifies SHA-256, and extracts them. It opens `.7z.001`
or `part1.rar` only — the tool combines the parts automatically.

```powershell
powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1
```

## Verify the download

Keep at least **10 GB free** (2.7 GB archive/parts + 3.1 GiB extracted + temporary
space). After downloading:

```powershell
Get-FileHash .\HemomemoUltra-People-v5.3.0.7z.001 -Algorithm SHA256
Get-FileHash .\HemomemoUltra-People-v5.3.0.7z.002 -Algorithm SHA256
7z t .\HemomemoUltra-People-v5.3.0.7z.001
```

For WinRAR:

```powershell
Get-FileHash .\HemomemoUltra-People-v5.3.0.part1.rar -Algorithm SHA256
Get-FileHash .\HemomemoUltra-People-v5.3.0.part2.rar -Algorithm SHA256
rar t .\HemomemoUltra-People-v5.3.0.part1.rar
```

`7z t` should report **Everything is Ok**; `rar t` should report **All OK**.
Compare SHA-256 values with the release page:
https://github.com/noity0/hemomemo-ai/releases/tag/v5.3.0-people

## Run the built-in checks

From the extracted folder:

```powershell
.\Hemomemo-Ultra-People.exe --selftest-server
.\Hemomemo-Ultra-People.exe --selftest-ui
.\Hemomemo-Ultra-People.exe --selftest-video
```

All three should exit with code **0**. The API server starts **OFF**; press
**Server ON** in the app only when you want the local API at `127.0.0.1:8790`.

## System requirements

- Windows 10/11 (64-bit) recommended; Windows 7/8 may work but is not recommended
- 4 GB RAM minimum, 8 GB recommended
- 10 GB free disk space for download + extraction
- No GPU required; optional GPU accelerates video rendering

See `README.md`, `QANOON.md`, `OWNERSHIP.md` and `LICENSE` for full details.
