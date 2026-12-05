# Hemomemo Ultra-People v5.2.0 - Complete Installation Guide

## Package formats

The complete app is published in **two official formats**. Both contain the
same app folder (906 files / 98 folders, ~2.49 GiB extracted). Choose one.

| Format | Files | Download |
|---|---|---|
| **7z Ultra** (recommended) | `HemomemoUltra-People-v5.2.0.7z` — 1 file | [Direct 7z](https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.7z) |
| **WinRAR** | `HemomemoUltra-People-v5.2.0.part1.rar` + `HemomemoUltra-People-v5.2.0.part2.rar` — **both required** | [Part 1](https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part1.rar) · [Part 2](https://github.com/noity0/hemomemo-ai/releases/download/v5.2.0-people/HemomemoUltra-People-v5.2.0.part2.rar) |

- **Main EXE:** `Hemomemo-Ultra-People.exe` (544,745,616 bytes)
- **Extracted size:** ~2.49 GiB (exact bytes on the release page)
- **Release page:** https://github.com/noity0/hemomemo-ai/releases/tag/v5.2.0-people

> GitHub's green **Code → Download ZIP** button downloads source code only,
> not the app. The app package is on GitHub Releases because the repo has a
> 100 MB per-file limit.

## Install with 7z Ultra (one file)

1. Download `HemomemoUltra-People-v5.2.0.7z` (~2 GB, single file).
2. Install free 7-Zip from https://www.7-zip.org/ if needed.
3. Right-click the `.7z` → **7-Zip → Extract** to a folder such as
   `D:\HemomemoUltra-People`.
4. Open the extracted folder and double-click `Hemomemo-Ultra-People.exe`.
5. First start can take up to a minute. If SmartScreen appears, choose
   **More info → Run anyway**.

WinRAR can also extract `.7z` (tested): open the `.7z` in WinRAR and choose
**Extract To**.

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
asks for 7z or WinRAR (2 parts), downloads the official release assets,
verifies SHA-256, and extracts them. In WinRAR mode it downloads both parts
into one folder, then extracts only part1 — the tool combines them.

```powershell
powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1
```

## Verify the download

Keep at least **7 GB free** (2 GB archive/parts + 2.5 GB extracted + temporary
space). After downloading:

```powershell
Get-FileHash .\HemomemoUltra-People-v5.2.0.7z -Algorithm SHA256
7z t .\HemomemoUltra-People-v5.2.0.7z
```

For WinRAR:

```powershell
Get-FileHash .\HemomemoUltra-People-v5.2.0.part1.rar -Algorithm SHA256
Get-FileHash .\HemomemoUltra-People-v5.2.0.part2.rar -Algorithm SHA256
rar t .\HemomemoUltra-People-v5.2.0.part1.rar
```

`7z t` should report **Everything is Ok**; `rar t` should report **All OK**.
Compare SHA-256 values with the release page:
https://github.com/noity0/hemomemo-ai/releases/tag/v5.2.0-people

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
- 7 GB free disk space for download + extraction
- No GPU required; optional GPU accelerates video rendering

See `README.md`, `QANOON.md`, `OWNERSHIP.md` and `LICENSE` for full details.
