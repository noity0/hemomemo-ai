# Quran and Hadith Provenance / Rights Notice

This file records where the sacred-text data in this package came from. It is
not a license grant. HMHS does not claim ownership of the translations or
hadith text; it claims only its own selection, filtering, formatting and
integration work.

## Quran

- Source: quran.com API v4, https://api.quran.com/api/v4
- Local files: `knowledge/quran/translations/*.min.json` (246 editions,
  96 languages) and `knowledge/quran/editions_index.json`
- Edition metadata: `knowledge/quran/editions_index.json` lists translator,
  language and direction. It does not contain a per-edition license field.
- Rights: each translation remains the property of its translator and/or
  publisher. Quran.com / Quran Foundation terms restrict copying,
  redistribution and inclusion of content in public packages without prior
  permission. See:
  - https://api-docs.quran.com/legal/developer-terms/
  - https://quran.com/terms-and-conditions
- `knowledge/quran/english_saheeh.pdf`: publisher and license metadata could
  not be verified. The code does not reference this PDF. Do not redistribute
  it without confirming its terms.

## Hadith

- Source: fawazahmed0/hadith-api,
  https://github.com/fawazahmed0/hadith-api
- Local files: `knowledge/hadith/` and `data/corpus_big/hadith_*.txt`
  (21 files: 7 books in Arabic, English and Urdu)
- The hadith-api project states the Unlicense for its own compilation. Its
  references include sunnah.com and other sites. The Unlicense does not
  automatically cover third-party translations or publisher-owned text.
- Sunnah.com states that it does not permit scraping or mass reproduction of
  entire books or collections. See https://sunnah.com/.
- Rights in the English/Urdu translations may belong to their translators or
  publishers. Verify permission before redistributing full collections.

## Other corpus sources

- `data/corpus_big/harvest_ilm.txt` — IslamQA-derived text
  (https://islamqa.info/); copyrighted material, attribution/permission may be
  required.
- `data/corpus_big/liveresearch.txt`, `data/corpus_big/crawl_ilm.txt` —
  Wikipedia-like or web-derived text. Wikipedia text is CC BY-SA 4.0 and
  requires attribution and share-alike compliance if used.
  https://creativecommons.org/licenses/by-sa/4.0/
- `data/corpus_big/learned_chat.txt` — app-generated memory; may quote sacred
  text and is not a new authoritative religious text.

## Policy

The app's purity filter (`knowledge/purity.py`) and source policy select Sunni
editions and reject excluded sources. That filter is a religious-content
policy, not a redistribution license. The app's read-only guard prevents the
chat model from editing or regenerating sacred text.

For commercial distribution, obtain permission from the relevant rights
holders or limit distribution to what the applicable terms allow. This is an
engineering notice, not legal advice.
