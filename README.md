# ☪ Hemomemo Ultra-People v5.1.0

**100% local Windows AI desktop app** by **Hafiz Muhammed Huzaifa Shamim (HMHS)**.
No cloud AI, no AI-platform API, no Ollama, no external LLM — the app runs
entirely on your own PC.

## ⬇️ DIRECT DOWNLOAD (v5.1.0 — Latest)

> GitHub har file par **2 GB limit** lagata hai, is liye poora (~2 GB) package
> **2 parts** me hai. Dono parts download karein aur ek hi folder me rakhein.

### 📦 Part 1: [HemomemoUltra-People-v5.1.0.zip.001](https://github.com/noity0/hemomemo-ai/releases/download/v5.1.0-people/HemomemoUltra-People-v5.1.0.zip.001)

**Direct link 1:** https://github.com/noity0/hemomemo-ai/releases/download/v5.1.0-people/HemomemoUltra-People-v5.1.0.zip.001

### 📦 Part 2: [HemomemoUltra-People-v5.1.0.zip.002](https://github.com/noity0/hemomemo-ai/releases/download/v5.1.0-people/HemomemoUltra-People-v5.1.0.zip.002)

**Direct link 2:** https://github.com/noity0/hemomemo-ai/releases/download/v5.1.0-people/HemomemoUltra-People-v5.1.0.zip.002

**Jorne ka tareeqa:** 7-Zip se Part 1 (`.zip.001`) par right-click → **7-Zip → Extract**.
7-Zip khud dono parts jor kar extract karta hai. Ya cmd me:
`copy /b HemomemoUltra-People-v5.1.0.zip.001 + HemomemoUltra-People-v5.1.0.zip.002 HemomemoUltra-People-v5.1.0.zip`
— phir us zip par **Extract All**.

### 🔧 Download Troubleshooting

If you encounter download errors, try these solutions:

1. **Network Issues:**
   - Check your internet connection
   - Try downloading again in a few minutes
   - Use a different network if available

2. **Extraction Issues:**
   - Use 7-Zip (recommended) for extraction
   - Try right-clicking the zip file and selecting "Extract All"
   - Use PowerShell: `Expand-Archive -Path "file.zip" -DestinationPath "."`

3. **File Size Issues:**
   - Ensure you have at least 1GB of free disk space
   - The complete version should be around 600MB
   - If the file is smaller, it may be corrupted - download again

### 📋 Download Verification

After downloading, verify your file:
- File size should be around 600MB
- The zip should contain 196+ files
- Extracted folder should include all necessary components

- **Latest release:** https://github.com/noity0/hemomemo-ai/releases/latest
- **Website:** https://hemomemo-ai.netlify.app/
- **GitHub Pages:** https://noity0.github.io/hemomemo-ai/

## Quick start

1. Download `HemomemoUltra-People-v5.1.0.zip` and extract it anywhere.
2. Keep `knowledge\`, `digitalbrain\` and `bin\` next to
   `Hemomemo-Ultra-People.exe`.
3. Run `Hemomemo-Ultra-People.exe`. First start can take up to a minute.
4. Ask in Roman Urdu or English.

No installation, no administrator rights, and no internet connection are
required. The app does **not** create a Windows startup entry, scheduled task
or background server. The API server starts **OFF**; press **Server ON** on
the API page only when you want it, and **Server OFF** to stop it.

## Release files

| File / folder | Description |
|---|---|
| `Hemomemo-Ultra-People.exe` | Main desktop app (single-file build, ~520 MB) |
| `knowledge\` | Pure Sunni Quran translations (246 editions) + 7 Sahih Hadith books in Arabic, English and Urdu (21 book files) + guard/source files |
| `digitalbrain\` | Local Digital Brain manifest, identity and knowledge index |
| `bin\ffmpeg.exe` | Local video encoder used by the video engine |
| `README.md` | This file |
| `QANOON.md` | Project rules and compliance |
| `OWNERSHIP.md` | Ownership and anti-rebrand notice |
| `VERSION.txt` | Version, owner and fingerprint |
| `LICENSE` | HMHS Proprietary License |

## What is new in v5.1.0

### 1. The whole answer system was rebuilt

The app now follows a real four-step path for every message:

1. **Recognize** — normalizes Roman Urdu/English, typos and shorthand.
2. **Understand** — a local layer (`model/comprehend.py`) finds the intent,
   question type, real topic words, comparison sides and the correct flow.
3. **Select and run the right flow** — social, owner, coding, math, video,
   Quran/Hadith, knowledge retrieval or research.
4. **Verify before answering** — the final answer must match the question.
   Off-topic notes, half comparisons and unrelated learned pairs are rejected
   instead of being pasted together.

This fixes the root cause of bad answers, not just one example. For example,
"queen harness vs deepseek harness" no longer returns an unrelated SQL/NoSQL
note; if both sides are not confirmed locally, the app says so honestly.

### 2. Real animated thinking bubble

The chat bubble animates while the real pipeline runs. It shows the actual
stages reported by `chat_once(progress=...)` — understanding, memory search,
reasoning, research, verification and learning. Stages that did not run are
never displayed.

### 3. Farewell is not a greeting

`bye`, `goodbye`, `Allah Hafiz`, `Khuda Hafiz` are handled as a distinct
farewell intent with their own reply. `salam` remains a greeting.

### 4. Safer local memory

Only answers that pass the topic/comparison gate are saved to learned memory.
Polluted old pairs were quarantined in `data\quarantine\` (originals kept, not
blindly deleted), so bad memories cannot keep producing bad answers.

### 5. Linking stays local

Auto-connect only looks at the app's own `digitalbrain\` folder. It does not
scan other drives, UNC paths, junctions, network shares or other PCs.

### 6. Pure Sunni knowledge

Quran and Hadith content excludes Shia, Qadiyani/Ahmadi, Baha'i, Quranist and
non-Muslim sources. Official links are kept for manual, owner-run fetching;
the app never downloads sacred text by itself.

### 7. Video and coding verified

- The local video engine generates real moving MP4 files and varies output
  between runs; ffmpeg is bundled in `bin\`.
- Coding requests return fenced code blocks with a **Copy** button in the
  desktop app.

## Main powers

| Power | How to use |
|---|---|
| Chat / knowledge | Ask normally in Roman Urdu or English |
| Coding | e.g. `python code likho jo fibonacci calculate kare` |
| Local video | Video tab, or `video banao <prompt>` in chat |
| Video modify | Video tab → Modify with a new prompt |
| Quran / Hadith | Ask a Quran/Hadith question; app uses local files only |
| API server | API page → **Server ON** (manual, default OFF) |
| Digital Brain link | Automatic local link to `digitalbrain\` |
| Self-tests | `--selftest-server`, `--selftest-video`, `--selftest-ui` |

> 🎮 **GameBot (Minecraft / PC agent): Coming soon.** It is not included in
> the v5.1.0 release package. Nothing is downloaded or started in the
> background for it.

## QANOON (rules)

- 100% local brain and knowledge. No OpenAI, Anthropic, Gemini, Ollama or
  other AI-platform connection.
- No cloud AI and no hidden background service.
- Server OFF at startup; no Windows autostart is created.
- Sacred text is read-only; editing requests are refused.
- Answers are honest: when local knowledge cannot verify a claim, the app says
  so instead of inventing one.

## Verification

The packaged EXE is checked with three headless self-tests:

- `--selftest-server` — server OFF at startup, no autostart entry, ON/OFF works.
- `--selftest-ui` — farewell/greeting routing, coding fence and Copy button.
- `--selftest-video` — engine generate, modify and UI generation produce valid
  MP4 files.

The official build is sealed with the owner key and a tamper-evident manifest
in `security\integrity.json`.

## Ownership

**Owner / Creator:** Hafiz Muhammed Huzaifa Shamim (HMHS)
**Fingerprint:** `HMHS-9865-76E6-8E7F`
**License:** HMHS Proprietary License — All Rights Reserved.

Copying, editing, rebranding, repackaging or redistributing the app, its
Digital Brain, model weights, knowledge corpus or branding without written
permission is prohibited. See `LICENSE` and `OWNERSHIP.md`.
