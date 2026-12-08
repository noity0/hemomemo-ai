# Hemomemo Ultra-People v5.3.0 - 2026-12-08

This is a **refresh of the complete People package** with the final local
brain. No model, data, knowledge, feature or working functionality was
removed. v5.3.0 supersedes the older packages; after v5.3.0 is fully uploaded
and verified, all v5.2.0-and-below zip archives are removed. MIT rights for
v5.2.0 and earlier remain preserved in `LICENSE-MIT`.

## What changed in v5.3.0

- **Final brain:** `model/checkpoints/hemomaster.npz` — validation loss
  **2.1513**, SHA-256
  `6263AE95C4528DC8E4E45719C203F445269B7D377C56C0274F9DD2A3FAA1ECF8`.
- **Both EXEs rebuilt:** the root People EXE and the standalone Brain EXE were
  rebuilt with the final model and data, then re-tested and re-sealed.
- **Faster start:** the root EXE no longer duplicates the 1 GB+ `model` and
  `data` folders inside the binary; it loads them from the package folders
  next to the EXE. On the build PC the main window now appears in about half a
  second instead of the previous slow start.
- **Server UI simplified:** one clear **Server ON/OFF** button replaces the
  manual and ultra-light server options. The API, Linking, QANOON and About
  sections now have a scrollbar plus mouse-wheel and touch-drag scrolling.
- **Two-part downloads:** GitHub allows under 2 GiB per release asset, so the
  package now ships as **exactly two 7z parts** and **two RAR parts**. Every
  part is under 2 GiB. Both parts are required; extract only `.7z.001` or
  `part1.rar`.
- **License transition documented:** future HMHS material is under the HMHS
  Proprietary License. The MIT License for **v5.2.0 and earlier** is preserved
  in `LICENSE-MIT`; prior MIT grants remain in force. Third-party software,
  Quran/Hadith translations and other third-party material remain under their
  own licenses (`THIRD_PARTY_LICENSES.md`, `licenses/`,
  `knowledge/SOURCES.md`).
- **Privacy cleanup:** the exact residential address was removed. The college
  (`DJ Science College, Karachi`) and city are retained. Owner details were
  first recorded on **8 November 2026** (commit `a3a778e`).
- **Anti-rebrand restriction:** the exact HMHS anti-rebrand sentence remains in
  `LICENSE`, `OWNERSHIP.md`, `README.md`, `QANOON.md`, `owner_data.txt`, both
  `llms.txt` files and both site `index.html` files.
- **UI/threading fix:** worker-thread UI updates use a thread-safe
  `queue.Queue` dispatcher instead of `self.after(0, ...)`.
- **Video compatibility shim:** `agent/video_gen_restored.py` is a valid
  compatibility shim re-exporting `agent.video_gen`.
- **Integrity re-sealed:** `security/integrity.json` and
  `PROTECTED_MANIFEST.sha256` were refreshed for the final files.
- **Self-tests:** `--selftest-server`, `--selftest-ui` and `--selftest-video`
  pass with exit code **0**.

## Downloads

| Format | Files | Notes |
|---|---|---|
| **7z Ultra** (recommended) | `HemomemoUltra-People-v5.3.0.7z.001` + `.7z.002` | both parts required; use 7-Zip |
| **WinRAR** | `HemomemoUltra-People-v5.3.0.part1.rar` + `.part2.rar` | both parts required; use WinRAR or 7-Zip |

**Main EXE:** `Hemomemo-Ultra-People.exe` in the extracted root folder.
**Standalone Brain EXE:** `dist\Hemomemo-Ultra-Brain.exe` (build output /
alternate brain build; **not** the main app).

**Extracted package:** 840 files / 82 folders, ~3.02 GiB.

**Part sizes:** 7z **2,097,152,000 + 551,156,169 bytes** (total
2,648,308,169); RAR **2,097,152,000 + 1,142,560,053 bytes** (total
3,239,712,053). RAR uses fast store mode (no compression), so it downloads
larger (~3.02 GiB) but builds and extracts fastest; every part is under 2 GiB.

## SHA-256

| File | SHA-256 |
|---|---|
| `HemomemoUltra-People-v5.3.0.7z.001` | `870000E4DB3F1F0A114FDD7C87D115F6180EAF11EB8D77D856B046B76955E09D` |
| `HemomemoUltra-People-v5.3.0.7z.002` | `E65E87E12CF72DE3BB4F62B6C6A8DB7DAD4BA2A11276E9F977A247CD3F630D5A` |
| `HemomemoUltra-People-v5.3.0.part1.rar` | `72F76C34A116D1102501F6484518F8CF7275177AB4A7D5B31A7C53DECEB595B5` |
| `HemomemoUltra-People-v5.3.0.part2.rar` | `1EB54523AD9D6C479634D5B7B5D9D17DB4735A93071B2220536D3C0EB8B33321` |
| `Hemomemo-Ultra-People.exe` | `AC2252422F072EB2DF6753E6C0A8CEE4604EDEAE8E54F83718F49CCA9F5FAC09` |
| `dist\Hemomemo-Ultra-Brain.exe` | `944DD3BCC75F1A1CE26A52DB2D35A05CD4F4B41D63AE6FBAAA035C8856F4EF48` |

## Verification

- `7z t HemomemoUltra-People-v5.3.0.7z.001` → **Everything is Ok**
- `rar t HemomemoUltra-People-v5.3.0.part1.rar` → **All OK**
- `Hemomemo-Ultra-People.exe --version`
- `Hemomemo-Ultra-People.exe --selftest-server` → exit code **0**
- `Hemomemo-Ultra-People.exe --selftest-ui` → exit code **0**
- `Hemomemo-Ultra-People.exe --selftest-video` → exit code **0**

## License and ownership

**Owner / Creator:** Hafiz Muhammed Huzaifa Shamim (HMHS)
**Fingerprint:** `HMHS-9865-76E6-8E7F`
**Official site:** https://hemomemo-ai.netlify.app
**Official repo:** https://github.com/noity0/hemomemo-ai

No one is allowed to copy, modify, rebrand, rename, resell, redistribute, or
remove the HMHS attribution from this software or its Digital Brain without
written permission from the owner. This applies to HMHS proprietary material
and does not restrict rights under the MIT License for v5.2.0 and earlier, or
rights under any third-party license.
