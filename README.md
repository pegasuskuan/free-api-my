# Free API MY — 馬來西亞能用的免費 AI API 目錄

免費 API 來來去去：模型下架、免費層開始要綁卡、試用悄悄結束。這個 repo 每天自動檢查每家還活著嗎，並特別標出**馬來西亞能不能註冊**（+86 實名那種直接標 ⛔）。

最後檢查：2026-12-23T07:14:00+00:00（UTC）· 存活看板見 [STATUS.md](STATUS.md) · 變更日誌見 [FREE-TIER-CHANGELOG.md](FREE-TIER-CHANGELOG.md)

| Provider | 狀態 | 馬來西亞註冊 | 綁卡 | 免費額度 | 免費模型 |
| --- | --- | --- | --- | --- | --- |
| **Groq** | 🟢 在線 | ✅ 可註冊 | 免綁卡 | ~30 RPM; ~1,000 requests/day (varies by model) | GPT-OSS 120B, Qwen3.8 27B, GPT-OSS 20B |
| **Google AI Studio** | 🟢 在線 | ✅ 可註冊 | 免綁卡 | Varies by model; per-model limits shown inside AI Studio. Warning: attaching billing switches calls to paid channel | Gemini 3.8 Flash, Gemini 3 Flash Preview, Gemini 3.1 Flash-Lite |
| **OpenRouter** | 🟢 在線 | ✅ 可註冊 | 免綁卡 | 20 requests/minute; 50 requests/day on free models (up to 1,000 with $10 topup) | Gemma 4 31B IT, Gemma 4 26B A4B IT, Nemotron 3.5 Super VL |
| **Cloudflare Workers AI** | 🟢 在線 | ✅ 可註冊 | 免綁卡 | 10,000 neurons/day | GPT OSS 120B, Qwen3.8 27B, Gemma 4 26B A4B |
| **NVIDIA NIM** | 🟢 在線 | ✅ 可註冊 | 免綁卡 | Up to ~40 RPM most models, no card; phone verification required — Malaysia +60 registration confirmed working by maintainer (some forum reports of SMS not arriving) | GLM-5.3 Flash, Gemma 4 31B IT, MiniMax M3.1 Flash |
| **Kilo AI Gateway** | ⚪ 未檢查 | ✅ 可註冊 | 免綁卡 | Free models zero cost, anonymous use allowed; exact per-IP allowance not officially published (third-party reports 100-200/hour/IP) | Nemotron 3.5 Super VL, Nemotron 3 Ultra 550B A55B |
| **Jina AI Reader** | 🟢 在線 | ✅ 可註冊 | 免綁卡 | Keyless 20 requests/minute; free key 500/minute + 10M tokens (non-commercial) | — |
| **Voyage AI** | ⚪ 未檢查 | ✅ 可註冊 | 免綁卡 | 200M free tokens per current model (50M domain models), one-time; no-card accounts throttled to 3 RPM / 10K TPM | Voyage 4, Voyage Code 4 |
| **SiliconFlow（矽基流動）** | ⚪ 未檢查 | ⛔ 馬來西亞卡關 | 免綁卡 | Small models free, but +86 phone/real-name required — blocked for Malaysia users | — |
| **SenseNova（日日新）** | ⚪ 未檢查 | ⛔ 馬來西亞卡關 | 免綁卡 | +86 phone/real-name required — blocked for Malaysia users | — |

## 怎麼維護

- 資料在 `data/providers.json`，README/STATUS 由 `scripts/generate.py` 產生，不要手改
- `scripts/check.py` 每天 ping 每家 endpoint（免 key，401/403 也算在線）
- GitHub Actions 每天自動跑檢查＋產生＋commit
- 發現哪家變了（下架、要綁卡、額度縮水），開 issue 回報

靈感來自 [nejib1/Free-LLM](https://github.com/nejib1/Free-LLM)，差異化在馬來西亞註冊可行性與實測標記。
