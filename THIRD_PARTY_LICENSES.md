# Third-Party Licenses and Notices

Hemomemo AI includes third-party software, data and sacred-text translations.
This file is a notice index, not a replacement for the licenses themselves.
The full license texts are in the `licenses/` folder. Each third-party
component remains under its own license; the HMHS proprietary license does not
apply to it and does not override it.

This file does not claim ownership of any third-party component. The HMHS
original work is described in `OWNERSHIP.md`.

## 1. Software and runtime components

| Component | Version / files | License | Full text |
|---|---|---|---|
| Python runtime | 3.12 (`python312.dll`, standard library, `pythonw.exe` where present) | PSF-2.0 | `licenses/Python-3.12-PSF.txt` |
| NumPy | 2.5.4 (`numpy` package, `numpy.libs\libscipy_openblas64_*.dll`) | BSD-3-Clause; bundled OpenBLAS and other components under their own notices | `licenses/NumPy-2.5.4-BSD-3-Clause.txt` |
| OpenCV | 4.13.0.92 and 5.0.0.93 (`cv2.pyd`, `cv2\*.dll`) | Apache-2.0; opencv-python wrapper is MIT | `licenses/OpenCV-4.13-Apache-2.0-and-Third-Party.txt`, `licenses/OpenCV-5.0-Apache-2.0-and-Third-Party.txt`, `licenses/OpenCV-Python-Wrapper-MIT.txt` |
| FFmpeg (OpenCV video I/O DLLs) | `cv2\opencv_videoio_ffmpeg4130_64.dll`, `cv2\opencv_videoio_ffmpeg500_64.dll` | LGPL-2.1 | `licenses/LGPL-2.1.txt` |
| Pillow | 11.3.0 (`PIL\*.pyd`) | MIT-CMU | `licenses/Pillow-11.3-MIT-CMU.txt` |
| pyttsx3 | 2.99 | MPL-2.0 | `licenses/MPL-2.0.txt` |
| comtypes | 1.4.17 | MIT | `licenses/comtypes-1.4.17-MIT.txt` |
| psutil | 7.2.2 | BSD-3-Clause | `licenses/psutil-7.2.2-BSD-3-Clause.txt` |
| pywin32 | 312 | PSF (package metadata); bundled `win32/License.txt` is BSD-3-Clause for Mark Hammond's work | `licenses/pywin32-312-LICENSE.txt`, `licenses/Python-3.12-PSF.txt` |
| Tcl/Tk | 8.6 (`tcl86t.dll`, `tk86t.dll`) | Tcl/Tk license | `licenses/Tcl-Tk-8.6-license.txt` |
| OpenSSL | 3.x (`libcrypto-3.dll`, `libssl-3.dll`) | Apache-2.0 | `licenses/Apache-2.0.txt` |
| libffi | 8.x (`libffi-8.dll`) | MIT | `licenses/libffi-8-MIT.txt` |
| zlib | 1.3.x (`zlib1.dll`) | zlib license | `licenses/zlib-1.3-zlib.txt` |
| Microsoft Visual C++ runtime | `VCRUNTIME140.dll`, `VCRUNTIME140_1.dll`, `MSVCP140.dll` where present | Microsoft Visual C++ Redistributable terms | `licenses/Microsoft-VCpp-Runtime.txt` |
| PyInstaller bootloader | 6.22.3 | GPLv2-or-later with the PyInstaller exception | `licenses/PyInstaller-6.22.3-GPLv2-with-exception.txt` |

Notes:

- The OpenCV Python wheels contain the OpenCV library (Apache-2.0) and
  additional third-party components; the full notices are in the
  `LICENSE-3RD-PARTY.txt` files copied into `licenses/`.
- The FFmpeg DLLs are included unmodified inside the OpenCV wheel. FFmpeg is
  licensed under LGPL-2.1. Source code and build information are available at
  https://ffmpeg.org/ and https://github.com/opencv/opencv-python. If you
  redistribute a modified build, comply with LGPL-2.1, including source
  availability and relinking rights.
- PyInstaller's special exception permits building and distributing
  proprietary applications with its bootloader. The GPLv2-or-later terms and
  the exception are in the full text.
- UPX was not found on the build machine and is not bundled. The `upx=True`
  setting in the spec has no effect when UPX is absent.
- The Microsoft Visual C++ runtime is redistributed under Microsoft's
  redistributable terms; see the notice file and
  https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution.

## 2. Sacred-text data and corpus

These are data files, not HMHS original authorship. HMHS claims its own
selection, filtering, formatting and integration work only. The underlying
texts remain subject to the rights of their translators, publishers and source
sites.

### Quran translations

- Location: `knowledge/quran/translations/` (246 editions, 96 languages) and
  `knowledge/quran/editions_index.json`.
- Source: quran.com API v4 (https://api.quran.com/api/v4) and
  https://quran.com/.
- Rights: each translation belongs to its translator and/or publisher. The
  editions index lists authors and languages but does not contain a license
  field. Quran.com / Quran Foundation terms restrict copying, redistribution
  and inclusion of content in public packages without permission. See
  https://api-docs.quran.com/legal/developer-terms/ and
  https://quran.com/terms-and-conditions.
- HMHS does not claim ownership of these translations. Redistribution of the
  full set requires permission from the relevant rights holders or a separate
  license review.

### Hadith files

- Location: `knowledge/hadith/` and `data/corpus_big/hadith_*.txt` (21 files:
  7 books in Arabic, English and Urdu).
- Source: fawazahmed0/hadith-api (https://github.com/fawazahmed0/hadith-api),
  which states the Unlicense for its compilation, with references to
  sunnah.com and other sources.
- Rights: the Unlicense covers the API compiler's own compilation. The
  underlying translations may carry separate publisher terms. Sunnah.com
  states that it does not permit scraping or mass reproduction of entire
  books or collections. See https://sunnah.com/.
- HMHS does not claim ownership of the hadith text or translations.
  Redistribution of full collections requires permission or a separate
  license review.

### Other corpus text

- `data/corpus_big/harvest_ilm.txt` contains IslamQA-derived text
  (https://islamqa.info/). IslamQA material is copyrighted; attribution and
  permission may be required.
- `data/corpus_big/liveresearch.txt` and `data/corpus_big/crawl_ilm.txt`
  contain Wikipedia-like or web-derived text. If the text is from Wikipedia,
  it is available under CC BY-SA 4.0 and requires attribution and
  share-alike compliance. See https://creativecommons.org/licenses/by-sa/4.0/.
- `data/corpus_big/learned_chat.txt` is app-generated memory and may quote
  sacred text; it is not a new authoritative religious text.
- `knowledge/quran/english_saheeh.pdf` is a 10.4 MB PDF whose publisher and
  license metadata could not be verified. The code does not reference it.
  Do not redistribute it without confirming its terms.

### Sacred-text policy

The app's purity filter and source policy are described in
`knowledge/SOURCES.md` and `knowledge/README.md`. The filter selects Sunni
editions; it does not grant redistribution rights. The app's read-only guard
prevents the chat model from editing or regenerating sacred text.

## 3. Fonts, icons, images and web assets

No third-party web fonts, CDN scripts, JavaScript libraries or icon-font
libraries were found in the web UI. The project icons and images
(`app/hemomemo.ico`, `app/hemomemo.png`, `web/*.png`, `public/*.png`) appear
to be original project assets and carry no third-party metadata. If a
third-party asset is later identified, add its notice here before release.

## 4. Build tools

- PyInstaller 6.22.3 (bootloader and build tool) — GPLv2-or-later with the
  PyInstaller exception; see above.
- Python 3.12 — PSF-2.0; see above.
- UPX — not used in this build; not bundled.

## 5. Compliance notes

- The HMHS proprietary license for future versions does not apply to
  third-party components and does not revoke the MIT License for v5.2.0 and
  earlier.
- Nothing in this file grants rights to third-party material. You must comply
  with each component's license and each sacred-text source's terms.
- For Quran/Hadith redistribution, obtain permission from the relevant rights
  holders or limit distribution to what the applicable terms allow.
- This is an engineering/licensing notice, not legal advice. For commercial
  redistribution, have the data permissions reviewed by a lawyer.

## 6. Contact

For license questions or corrections:

Hafiz Muhammed Huzaifa Shamim (HMHS)
Email: laptopshampoo@gmail.com
Official site: https://hemomemo-ai.netlify.app
Official repo: https://github.com/noity0/hemomemo-ai
