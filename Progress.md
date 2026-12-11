# Progress

> 專案進度與結果紀錄。最新的在最上面。詳細設計見 [experiment_plan.md](background_file/experiment_plan.md)。

## 狀態總覽

| 項目 | 狀態 | 備註 |
|---|---|---|
| 實驗規劃 | ✅ v2 | E1–E6b、消融 A–D、切分、預算規範（見 plan） |
| 環境 / Git / GitHub | ✅ 完成 | conda `group_project`、repo 已推上 GitHub |
| AI 團隊 (subagents) | ✅ 完成並測試 | qa (Opus)、research (Sonnet)、code_review (Opus) |
| 價格查詢 & 資料集細節 | ✅ 完成 | `docs/research_notes.md` |
| 合成資料生成 | ✅ 完成 + agy/Copilot 審查並修正 | 領域改為通用零售交易資料 |
| 資料切分 (`data/splits/`) | ✅ 完成 | dev / locked test |
| Pipeline (screen → RAG → LLM → verify) | ✅ 完成 + code_review 修正 | `src/run.py`、`src/metrics.py` |
| 試跑 & 成本估算 | 🔄 進行中 | dev pilot |
| E1–E6b 正式實驗 | ⬜ 未開始 | |
| 中文報告 (5–6 頁) | ⬜ 未開始 | |
| 英文報告 | ⬜ 未開始 | |

## API 花費紀錄（上限 NT$1,000，使用者已核准整個專案在此範圍內；NT$950 自動暫停）

| 日期 | 實驗 | 模型 | 呼叫次數 | 花費 (USD) | 累計 (NT$) |
|---|---|---|---|---|---|
| — | — | — | — | — | 0 |

## 實驗結果

（尚無）

## 日誌

### 2026-12-11
- 收集資料：作業要求、同學草稿、Milestone 1–3、Milestone 2 docx（15 項風險清單）、Data License Agreement 範本
- 完成實驗規劃 v1；決定模型 = Claude Opus vs. gpt-6.2-sol，不做本地模型、移除 E7
- 新增 E6b 知名度偏見測試；新增資料切分（example pool / dev / locked test）與預訓練污染對策
- 建立 `.gitignore`（排除 `.env`、PDF/DOCX、同學草稿）、`requirements.txt`、conda 環境、`CLAUDE.md`
- 建立並測試 3 個 subagent，皆可正常呼叫
- research：價格與資料集細節 → `docs/research_notes.md`；資料抽樣與切分（CUAD 20、ContractNLI 30 份 test）
- 合成資料（E1 44 句、E5 21 份、E6 20 份、E6b 15 份）經 agy + Copilot 審查；修正 E5 多重矛盾、E6 改寫語意偏移；依使用者決定改用通用零售資料領域
- regex 免費預檢：explicit 16/16、inferred 0/14、negative 誤報 0/14
- code_review 指出 12 項問題（pilot 偷看 test、RAG 未縮短 context、截斷回應被快取等），已全部修正
- 使用者核准整個專案 API 花費 ≤ NT$1,000（自動暫停門檻改為 NT$950）
- E3 dev pilot（1 份合約 × 4 設定）：Opus NT$6.9、gpt NT$1.8，JSON 全部解析成功
