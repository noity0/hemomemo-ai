# OWNERSHIP & ANTI-REBRAND NOTICE

## Owner

**Hafiz Muhammed Huzaifa Shamim (HMHS)**  
Email: laptopshampoo@gmail.com  
Instagram: huzaifa_464  
Personal site: https://hmhsgame.netlify.app

Owner details first recorded: **8 November 2026** (commit `a3a778e`,
13:31 PKT). The exact residential address is withheld from this package for
privacy; the college and city details are retained.

## What HMHS owns

Hemomemo AI's original code, architecture, Digital Brain, trained model
weights, original corpus selection and arrangement, video engine, audio
engine, design, documentation and name are the original work of the owner.
**Copyright (c) 2026. All rights reserved.**

The package also contains third-party software and third-party Quran/Hadith
translations. Those are **not** claimed as HMHS original work and remain under
their own licenses. See `THIRD_PARTY_LICENSES.md`, `licenses/` and
`knowledge/SOURCES.md`.

No one is allowed to copy, modify, rebrand, rename, resell, redistribute, or
remove the HMHS attribution from this software or its Digital Brain without
written permission from the owner. This applies to HMHS proprietary material
and does not restrict prior MIT grants or third-party licenses.

## Ownership fingerprint

Every official build carries this fingerprint:

```
HMHS-9865-76E6-8E7F
```

It appears in the app (QANOON / About / Owner Control), in generated video
metadata, in the sidecar JSON, and in the ownership certificate.

## Official sources only

- Site: https://hemomemo-ai.netlify.app
- Repo: https://github.com/noity0/hemomemo-ai
- Releases: https://github.com/noity0/hemomemo-ai/releases

If you downloaded Hemomemo AI from anywhere else, it is not an official
HMHS build.

## What the app checks

At startup and on demand, the app verifies:

1. The SHA-256 hashes of critical files.
2. The HMAC seal of the ownership manifest.
3. The SHA-256 hash of the EXE (when running the packaged EXE).
4. That the HMHS owner name is still present in the license, README, QANOON,
   owner module and model card.

If anything is changed, the app shows **MODIFIED / UNOFFICIAL** instead of
**OFFICIAL HMHS BUILD**. Owner-only controls stay locked without the owner
key.

## Owner control

Owner mode is unlocked with a private owner key. Only then can the owner:

- change the video watermark setting;
- re-seal the integrity manifest after a legitimate update;
- rotate the owner key;
- export the signed owner certificate.

The owner key is **never** included in the app, ZIP, GitHub repo or website.
It is stored only on the owner's own machine.

## License transition

Hemomemo AI **v5.2.0 and earlier** were released under the **MIT License**.
Those grants remain in force and are not revoked by the proprietary license
for future versions. A copy of the MIT License is in `LICENSE-MIT`.

Future original HMHS material is proprietary under `LICENSE`. Third-party
components and sacred-text translations remain under their own licenses; the
HMHS license does not override them.

## Can someone use an AI model to replace my name?

Technically, anyone with enough skill can edit an offline program or rebuild
it from source. No offline EXE can be made 100% impossible to modify. This
project therefore uses **layered protection**:

- **Legal:** proprietary license for future versions, copyright, trademark
  and DMCA/takedown rights, while preserving prior MIT grants.
- **Technical:** signed manifest, file hashes, EXE hash, owner fingerprint,
  HMHS watermarks in videos, attribution in the UI and model card.
- **Detection:** a modified build breaks the seal and is flagged as
  unofficial; it cannot produce a valid HMHS owner certificate.
- **Control:** branding/watermark/re-seal actions require the private owner
  key, which is not distributed.

This makes rebranding **detectable, legally actionable and operationally
incomplete** - not literally impossible. That is the honest, strongest
offline protection available.

## If you see a stolen copy

1. Save the page/link, screenshots and the downloaded file.
2. Compare its owner name/fingerprint with the official values above.
3. Report it to the platform (GitHub, Netlify, host, app store) as copyright
   infringement.
4. Contact the owner at laptopshampoo@gmail.com with the evidence.

## License

See `LICENSE` (future proprietary material), `LICENSE-MIT` (v5.2.0 and
earlier) and `THIRD_PARTY_LICENSES.md` (third-party components and sacred-text
sources). Copying, rebranding, redistributing, selling or training other AI
models on HMHS proprietary material is prohibited without written permission.
Nothing in this notice restricts rights under the MIT License or any
third-party license.
