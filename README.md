# ☪ Hemomemo AI — Apna Dimagh (v5.0.0, 100% Local)

**Apna AI, apne PC par.** Koi cloud AI nahi, koi AI-platform API nahi, koi
Ollama nahi, koi bahar ka LLM nahi. Hemomemo AI ka dimagh, yaad aur ilm sab
aap ke computer par rehte hain.

[![Download Latest ZIP](https://img.shields.io/badge/DOWNLOAD-v5.0.0_Ultra--People-2ea44f?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases/download/v5.0.0-people/HemomemoUltra-People-v5.0.0.zip)
[![Saare Releases](https://img.shields.io/badge/Releases-Saare_Versions-0969da?style=for-the-badge&logo=github)](https://github.com/noity0/hemomemo-ai/releases)

**Ek click = poora app (~520 MB):** desktop app + local dimagh + Quran/Hadith
knowledge + Digital Brain + local video engine + coding AI + manual API server.

**Latest release:**
https://github.com/noity0/hemomemo-ai/releases/latest

Har naya update isi release page par aata hai. ZIP ka naam version ke sath
badalta hai, is liye purani file se confuse na hon — hamesha latest release
se download karein.

---

## 🆕 Naya — v5.0.0 (2026-12-05)

### 1. Poora jawab-system theek kiya (root fix, sirf ek jawab nahi)

Har message ab char marhala se guzarta hai:

1. **Recognize** — Roman Urdu/English, typo aur shorthand samajhta hai.
2. **Understand** — local `model/comprehend.py` intent, sawal ki qism, asli
   topic-words, comparison ke dono pehlu aur flow nikalta hai.
3. **Select + run flow** — social, owner, coding, math, video, Quran/Hadith,
   knowledge retrieval ya research — sahih rasta chunta hai.
4. **Verify** — jawab sawal ke topic par hai ya nahi, aur comparison ke dono
   taraf cover hue ya nahi. Off-topic note ya adhoora comparison reject hota
   hai; jhoota jawab nahi diya jata.

Misal: **"queen harness vs deepseek harness"** ab SQL/NoSQL ka be-tukka note
nahi deta. Jab dono taraf ka pakka local ilm na ho, app saaf bata deta hai.

### 2. Asli animated "Soch raha hoon…" bubble

Chat me bubble asli animation dikhata hai aur wohi stages likhta hai jo
`chat_once(progress=...)` waqai chala raha hai — samajh, yaad-search, soch,
research, verify, seekh. Jo stage nahi chala, wo dikhaya nahi jata.

### 3. Bye / Allah Hafiz ab alag farewell hai

`bye`, `goodbye`, `Allah Hafiz`, `Khuda Hafiz` ka apna farewell jawab hai.
`salam` greeting hi rehta hai. "bye matlab" ka seedha, sahi matlab aata hai.

### 4. Saaf local memory

Sirf topic/comparison-gate pass karne wale jawab learned memory me jate hain.
Purani polluted entries `data\quarantine\` me alag kar di gayi hain (delete
nahi — originals mehfooz), taake ghalat yaad dobara ghalat jawab na de.

### 5. Linking 100% local

Auto-connect sirf app ke apne `digitalbrain\` folder ko dekhta hai. Doosri
drives, UNC paths, junctions, network shares ya doosre PCs ko nahi chhoota.

### 6. Pure Sunni Quran + Hadith

Shia, Qadiyani/Ahmadi, Baha'i, Quranist aur non-Muslim sources shamil nahi.
Official links manual fetch ke liye hain; app khud sacred text download nahi
karta.

### 7. Server kabhi khud ON nahi hota

App launch par server **OFF** rehta hai. API page par **Server ON** dabane se
chalta hai, **Server OFF** se band. App Windows startup entry, scheduled task
ya background server khud nahi banata.

### 8. Video + coding verify

- Local video engine asli moving MP4 banata hai, har generation alag hoti hai,
  aur `bin\ffmpeg.exe` package ke sath aata hai.
- Coding sawalon ka jawab fenced code block me aata hai, desktop app me
  **Copy** button ke sath.

### 9. GameBot — Coming soon

GameBot (Minecraft/PC agent) is release me **shamil nahi**. Us par kaam jari
hai aur wo **coming soon** hai. App uske liye background me kuch download ya
start nahi karti.

---

## ⬇️ Download aur chalana

| Step | Kya karein |
|---|---|
| 1 | Upar green button se `HemomemoUltra-People-v5.0.0.zip` download karein |
| 2 | ZIP ko kisi bhi folder me extract karein |
| 3 | `Hemomemo-Ultra-People.exe` chalayein |
| 4 | Pehla start 30–60 second le sakta hai — wait karein |
| 5 | Roman Urdu ya English me sawal poochein |

Install ki zaroorat nahi, admin rights nahi, internet zaroori nahi.

**ZIP ke andar:** `Hemomemo-Ultra-People.exe` + `bin\ffmpeg.exe` +
`knowledge\` + `digitalbrain\` + `README.md`, `QANOON.md`, `OWNERSHIP.md`,
`VERSION.txt`, `LICENSE` aur `security\integrity.json`.

---

## 🧠 Ye kaam kaise karta hai

```
aap ka sawal
    |
    v
[1] RECOGNIZE  — typo / Roman Urdu / shorthand normalize
    |
    v
[2] UNDERSTAND — intent + qtype + topic-words + comparison sides + flow
    |
    v
[3] FLOW       — social | owner | coding | math | video | sacred | knowledge | research
    |
    v
[4] LOCAL BRAIN + YAAD + ILM — pure-NumPy LSTM + local retrieval
    |
    v
[5] VERIFY     — topic-match + comparison-match + honesty gate
    |
    v
aap ko jawab
```

- Dimagh: local pure-NumPy LSTM checkpoint (`model/checkpoints/`).
- Yaad: local episodic aur learned memory files.
- Ilm: `data/corpus_big/` + `knowledge/` (Quran/Hadith).
- Video: local procedural engine + bundled ffmpeg.
- Server: local API, sirf manual ON par.

Koi token, quota, cloud key ya bahar ka AI server nahi.

---

## ✨ Powers

| Power | Istemal |
|---|---|
| Chat / ilm | Normal sawal — Roman Urdu ya English |
| Coding | `python code likho jo fibonacci calculate kare` |
| Local video | Video tab, ya `video banao <prompt>` |
| Video modify | Video tab → Modify |
| Quran / Hadith | Sawal poochein — sirf local Sunni files |
| Digital Brain | App ke `digitalbrain\` folder se local link |
| API server | API page → Server ON (default OFF) |
| GameBot | **Coming soon** — is release me nahi |

---

## 🌐 Local API (manual)

API server default **OFF** hai. API page se ON karne par:

- `http://127.0.0.1:8790`
- `GET /health`
- `GET /v1/models`
- `POST /v1/chat`
- `POST /v1/chat/completions` (OpenAI-shape facade)
- Local API keys, PBKDF2-hashed, aap ke PC par

Ye sirf aap ke PC ka local server hai. Koi cloud AI platform nahi.

---

## 📜 QANOON

- 100% local dimagh aur knowledge — no OpenAI / Anthropic / Gemini / Ollama.
- Server OFF at startup; koi Windows autostart nahi.
- Sacred text read-only; edit requests refused.
- Honest answers: local ilm se tasdeeq na ho to app saaf mana karta hai.
- Owner ke bina copy, edit, rebrand, repackage ya redistribute karna mana hai.

---

## 🕌 Knowledge purity

| Item | Detail |
|---|---|
| Quran | 246 Sunni translations/editions |
| Hadith | 7 Sahih books — Bukhari, Muslim, Abu Dawud, Tirmidhi, Nasa'i, Ibn Majah, Malik |
| Languages | Arabic, English, Urdu (21 book files) |
| Excluded | Shia, Qadiyani/Ahmadi, Baha'i, Quranist, non-Muslim sources |
| Fetch | Manual, owner-only script; app khud download nahi karta |

Details: `knowledge/SOURCES.md` aur `knowledge/PURITY.json`.

---

## 🧪 Verification

Release se pehle packaged EXE par ye headless tests chalte hain:

- `--selftest-server` — OFF at startup, no autostart, ON/OFF works.
- `--selftest-ui` — farewell/greeting, coding fence, Copy button.
- `--selftest-video` — engine generate + modify + UI generate, valid MP4.

Official build `security/integrity.json` me owner-key seal ke sath aata hai.

---

## 👤 Owner

**Hafiz Muhammed Huzaifa Shamim (HMHS)**
Fingerprint: `HMHS-9865-76E6-8E7F`

Copyright (c) 2026. All rights reserved.
License: HMHS Proprietary License — see `LICENSE` and `OWNERSHIP.md`.

---

## 🔗 Links

- **GitHub:** https://github.com/noity0/hemomemo-ai
- **Latest release:** https://github.com/noity0/hemomemo-ai/releases/latest
- **GitHub Pages:** https://noity0.github.io/hemomemo-ai/
- **Netlify:** https://hemomemo-ai.netlify.app/
