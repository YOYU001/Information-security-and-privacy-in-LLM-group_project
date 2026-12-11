# Progress

> 專案進度與結果紀錄。最新的在最上面。詳細設計見 [experiment_plan.md](background_file/experiment_plan.md)。

## 狀態總覽

| 項目 | 狀態 | 備註 |
|---|---|---|
| 實驗規劃 | ✅ 完成 v1 | E1–E6 + E6b、消融 A–D、資料切分 |
| 環境 / Git / GitHub | ✅ 完成 | conda `group_project`、repo 已推上 GitHub |
| AI 團隊 (subagents) | ✅ 完成並測試 | qa (Opus)、research (Sonnet)、code_review (Opus) |
| 價格查詢 & 資料集細節 | ⬜ 未開始 | research agent |
| 合成資料生成 | ⬜ 未開始 | 生成後交 agy + Copilot CLI 審查 |
| 資料切分 (`data/splits/`) | ⬜ 未開始 | |
| Pipeline (screen → RAG → LLM → verify) | ⬜ 未開始 | |
| 試跑 & 成本估算 | ⬜ 未開始 | |
| E1–E6b 正式實驗 | ⬜ 未開始 | |
| 中文報告 (5–6 頁) | ⬜ 未開始 | |
| 英文報告 | ⬜ 未開始 | |

## API 花費紀錄（上限 NT$1,000，NT$700 時暫停確認）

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
