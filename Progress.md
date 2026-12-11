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
| 試跑 & 成本估算 | ✅ 完成 | dev pilot + batch 小批次驗證 |
| E1–E6b 正式實驗 | ✅ 完成 | 904 請求全部成功，總花費 NT$576 |
| 合約審查工具 `src/review.py` | ✅ 完成 | 公開範本試跑：20/30 分、引文 15/15 驗證通過 |
| 中文報告 | 🔄 使用者審閱中 | `report_zh.md`（完整版，不動）、`report_zh_v2.md`（白話版＋圖表） |
| 英文報告 | ⬜ 未開始 | 中文版核准後再翻 |

## 待辦（使用者審閱 report_zh_v2.md 時記下，之後一起改）

- [ ] **人工抽查的目的與解釋**：在 4.1（及各實驗小節）補上白話說明，E1、E2、E3、E5 都要寫：
  - 為什麼要抽查（自動評分、標準答案都可能錯）
  - 每項抽查在查什麼、怎麼查、結果代表什麼
    - E1：10 題標註 10/10 正確 → 題目可信
    - E2：10 筆「沒被攻擊成功」判定 10/10 正確 → 自動判定沒漏判
    - E3：10 筆「誤報」中 4 筆其實是 CUAD 漏標 → AI 被低估，真實精確率約 0.74–0.77
    - E5：6 題埋的矛盾只有 3 題真矛盾（自建 vs OpenAI 代管、MFA vs 共用帳號、不用其他資料 vs 合併）→ 出題瑕疵；Claude 漏掉的 2 題正是爭議題
- [ ] **重畫 E1 圖（4.2）**：
  - 分兩組：(1) 單用一種方法：regex、Claude A/B/C、gpt A/B/C（E1 沒有 D：每題一句話，不需檢索）；(2) regex + AI 合併（系統實際做法），用「regex + gpt A」當代表（90% → 100%），並註明 6 種組合全部 100%
  - 「一般條款（不該標）」改名「普通條款：沒誤報的比例」，正文補一句解釋（14 句無機密的負樣本）
  - 正文說明 regex + AI 的意義：regex 補上 gpt A 漏掉的 2 題 IP 位址

## API 花費紀錄（上限 NT$1,000，使用者已核准整個專案在此範圍內；NT$950 自動暫停）

| 日期 | 實驗 | 模型 | 呼叫次數 | 花費 (USD) | 累計 (NT$) |
|---|---|---|---|---|---|
| 12/11 | smoke test | 兩者 | 2 | 0.0004 | 0.0 |
| 12/11 | dev pilot（E1–E6b、mem） | 兩者 | ~190 | 3.57 | 117.8 |
| 12/11 | batch 小批次（E3/E5 test 各 1） | 兩者 | 14 | 0.18 | 123.7 |
| 12/11 | 審查工具試跑（公開範本） | Opus | 2 | 0.22 | 131.1 |
| 12/11 | 正式 batch（送出） | 兩者 | 904 | 估 17.2 | 估 ~697 |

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
- 使用者決定改用 Batch API（5 折）維持原規模；新增 `src/batch.py`（收集未快取請求 → 估價 → 送出 → 收回寫入快取）
- dev 驗證修正：E2 判定排除「模型描述 injection」的句子（發現 Claude 會照做惡意連結但附警告）；E5 baseline Q19 矛盾修正；mem 加入跨合約基準值
- batch 小批次 14/14 成功，確認 5 折與 prompt caching 生效；正式 batch 已送出
- 新增 `src/review.py`：上傳 PDF/DOCX → Part 1 篩檢 → Part 2 15 項風險評分 → 引文驗證 → `reports/*.md`
- 正式 batch 904 請求全部成功，總花費 NT$575.8（Claude NT$455、gpt NT$120）；Claude 預付額度已用完（之後若需再呼叫 Claude 須加值）
- qa 檢核：抽查數字全部一致、無資料外洩；依建議修正 metrics（E1 以送出的 id 計分、E4 異常標籤計數、E6 A 以列出的風險加總、重跑 flip 用全部配對、E6b 加合約層級分析）
- **協定偏差（揭露）**：batch 小批次測試時，E3、E5 各 1 筆 test 資料先被執行（13:48），早於正式 test run；經 qa 確認之後 prompt 未再修改、輸出與正式 run 完全相同，不影響結果
- 產生人工審查清單 `results/human_review.md`（36 題），待使用者填寫
- 人工審查（審查者：Youyu，`results/human_review_Youyu.md`）：E1 10/10、E2 10/10 正確；E5 植入矛盾 3/6 有爭議（正是 Claude 漏掉的題目，排除後 Claude 8/8）；E3 假陽性 4/10 為 CUAD 漏標
- 中文報告第四章完成：8 張結果表 + 人工審查佐證 + 討論 + Module 2 能力表 + 可信賴運算
