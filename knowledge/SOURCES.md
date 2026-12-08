# SACRED TEXT SOURCES — PURE SUNNI ONLY

Owner: **Hafiz Muhammed Huzaifa Shamim (HMHS)**

> Rights note: the Quran translations and Hadith translations below are
> third-party works. HMHS claims only its selection, filtering, formatting and
> integration. See `THIRD_PARTY_LICENSES.md` and
> `licenses/Quran-Hadith-Provenance.md` before redistributing the data.

## Quran

| Item | Value |
|---|---|
| Official site | https://quran.com |
| API | https://api.quran.com/api/v4 |
| Arabic | Uthmani script |
| English | Saheeh International (translation id 20) |
| Policy | Sunni (Quran Foundation) only |

Fetch (manual, owner only):

```powershell
python knowledge\fetch_sacred.py --fetch-quran
```

The app itself never calls the network. Fetched files go to
`knowledge/quran/official/`.

## Hadith

| Item | Value |
|---|---|
| Official site | https://sunnah.com |
| Open mirror | https://github.com/fawazahmed0/hadith-api |
| Books | Bukhari, Muslim, Abu Dawud, Tirmidhi, Nasa'i, Ibn Majah, Malik |
| Languages | Arabic, English, Urdu |
| Policy | Sahih/Sunan only; zaeef grading metadata kept |

Fetch (manual, owner only):

```powershell
python knowledge\fetch_sacred.py --fetch-hadith
```

## What is excluded

The purity filter (`knowledge/purity.py`) removes these from the app copy:

- Shia translations/tafsirs (e.g. Ali Quli Qarai, Zeeshan Haider Jawadi,
  Muhammad Hussain Najafi, the Iranian Persian tafsirs, The Study Quran).
- Qadiyani/Ahmadi editions (also scanned by `harvest/source_policy.py`).
- Baha'i translations (Hadi Abdollahian editions).
- Quranist / munkir-e-hadith editions (The Monotheist Group, Edip Yuksel,
  Yasar Nuri Ozturk, Shabbir Ahmed, Dr Kamal Omar, Al Bilal Muhammad).
- Non-Muslim orientalist translations (Arberry, Sale, Rodwell, Palmer,
  Dawood, Nykl, Hrbek, Sablukov, Krachkovsky, Keyzer, Leemhuis, Bielawski,
  Bernstrom, Van De Taal).
- Unknown/anonymous editions.

The original full dataset remains outside the app in
`D:\DigitalBrain\knowledge\` and is never deleted by the filter.

## Verify

```powershell
python knowledge\fetch_sacred.py --check
```

This runs the purity filter, scans for Qadiani/Ahmadi markers, and writes
`knowledge/PURITY.json` plus `knowledge/SOURCES.json`.
