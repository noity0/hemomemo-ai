# Hemomemo Ultra-People v5.3.0

## Complete AI Desktop Application

Hemomemo Ultra-People is a comprehensive AI desktop application that combines
chat, coding, video generation, and local Digital Brain linking — all 100%
local with no external AI dependencies.

## Download (two formats)

**7z Ultra (recommended):** `HemomemoUltra-People-v5.3.0.7z.001` +
`HemomemoUltra-People-v5.3.0.7z.002` (**both parts required**, ~2.47 GiB total).
Download both into one folder, then right-click `.7z.001` → **7-Zip →
Extract** to a folder like `D:\HemomemoUltra-People` (~3.02 GB). 7-Zip reads
part2 automatically; do not rename or delete either part.

**WinRAR:** `HemomemoUltra-People-v5.3.0.part1.rar` +
`HemomemoUltra-People-v5.3.0.part2.rar` (**both parts required**).
Download both into the same folder, then right-click `part1.rar` →
**WinRAR → Extract to "HemomemoUltra-People\"**. WinRAR automatically reads
part2. Do not rename or delete either part.

Run `Hemomemo-Ultra-People.exe`; no installer and no admin rights required.
Exact sizes and SHA-256 are on the GitHub release page:
https://github.com/noity0/hemomemo-ai/releases/latest

**One-click helper:** run `DOWNLOAD-HEMOMEMO.bat` or
`powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1`; it asks
for 7z or WinRAR (2 parts), downloads, verifies SHA-256 and extracts.

**Cross-compatible:** 7z can be extracted with 7-Zip **or** WinRAR (tested).
RAR parts can be extracted with WinRAR **or** 7-Zip. Both RAR parts must stay
in the same folder; extract only `part1.rar` and the tool combines them
automatically.

## Features

### Chat & Coding
- **Local AI chat** with contextual memory
- **Code generation** in multiple languages
- **Fenced code blocks** with Copy button
- **No external API calls**

### Video Generation
- **874 video types** across 35 categories
- **624 motion & graphic effects** with 22 effect categories
- **12 audio-reactive effects**
- **100% local rendering** — ffmpeg is embedded inside the EXE
  (no separate `bin\ffmpeg.exe` is shipped in v5.3.0)
- **MP4 export** with proper metadata
- **Video modification** capability

### Local Digital Brain Linking
- **100% local** — no external computers needed
- **Complete Digital Brain content** embedded locally
- **Offline operation** guaranteed
- **No external dependencies**

### API Server
- **Local API server** (127.0.0.1:8790)
- **ON/OFF controls** in the app
- **Manual ON/OFF** — server starts only when you press Server ON
- **Web interface** available locally

## Technical Specifications

### Video Generation
- **Duration**: Up to 5 minutes
- **Resolution**: 720p to 4K
- **FPS**: 24-120 fps
- **Format**: MP4 H.264 / local encoder
- **Audio**: Local TTS + procedural music
- **Effects**: Zoom, pan, blur, transitions, weather, etc.

### System Requirements
- **Windows** 10/11 (64-bit) — Windows 7/8 may work but is not recommended
- **RAM**: 4 GB minimum, 8 GB recommended
- **Storage**: 10 GB free (2.7 GB archive/parts + 3.1 GiB extracted + temporary)
- **GPU**: Optional (accelerates rendering)
- **Internet**: Not required after download

## Verification

Run these from the extracted folder:

```powershell
.\Hemomemo-Ultra-People.exe --selftest-server
.\Hemomemo-Ultra-People.exe --selftest-ui
.\Hemomemo-Ultra-People.exe --selftest-video
```

All three should exit with code **0**.

Archive tests:

```powershell
7z t HemomemoUltra-People-v5.3.0.7z.001
rar t HemomemoUltra-People-v5.3.0.part1.rar
```

Both should report **Everything is Ok / All OK**.

## Ownership

Owner / Creator: **Hafiz Muhammed Huzaifa Shamim (HMHS)**
Fingerprint: `HMHS-9865-76E6-8E7F`
Owner details first recorded: **8 November 2026** (commit `a3a778e`)
License: **HMHS Proprietary License for future versions; v5.2.0 and earlier
MIT.** Third-party components and sacred-text translations remain under their
own licenses.

No one is allowed to copy, modify, rebrand, rename, resell, redistribute, or
remove the HMHS attribution from this software or its Digital Brain without
written permission from the owner. This applies to HMHS proprietary material
and does not restrict prior MIT grants or third-party licenses.

See `README.md`, `QANOON.md`, `OWNERSHIP.md`, `LICENSE`, `LICENSE-MIT` and
`THIRD_PARTY_LICENSES.md` for full details.
