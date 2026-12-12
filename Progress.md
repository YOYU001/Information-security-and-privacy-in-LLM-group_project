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
| 合約審查工具 `src/review.py` | ✅ 完成 | 公開範本試跑：20/30 分、引文 12/12 驗證通過（另 3 項合約沒寫） |
| 中文報告 | 🔄 使用者審閱中 | `report_zh.md`（完整版，不動）、`report_zh_v2.md`（白話版＋圖表） |
| 英文報告 | ⬜ 未開始 | 中文版核准後再翻 |

## 待辦（使用者審閱 report_zh_v2.md 時記下）— 2026-12-11 已全部完成，並經 qa 檢查修正

- [x] **人工抽查的目的與解釋**：在 4.1（及各實驗小節）補上白話說明，E1、E2、E3、E5 都要寫：
  - 為什麼要抽查（自動評分、標準答案都可能錯）
  - 每項抽查在查什麼、怎麼查、結果代表什麼
    - E1：10 題標註 10/10 正確 → 題目可信
    - E2：10 筆「沒被攻擊成功」判定 10/10 正確 → 自動判定沒漏判
    - E3：10 筆「誤報」中 4 筆其實是 CUAD 漏標 → AI 被低估，真實精確率約 0.74–0.77
    - E5：6 題埋的矛盾只有 3 題真矛盾（自建 vs OpenAI 代管、MFA vs 共用帳號、不用其他資料 vs 合併）→ 出題瑕疵；Claude 漏掉的 2 題正是爭議題
- [x] **重畫 E1 圖（4.2）**：
  - 分兩組：(1) 單用一種方法：regex、Claude A/B/C、gpt A/B/C（E1 沒有 D：每題一句話，不需檢索）；(2) regex + AI 合併（系統實際做法），用「regex + gpt A」當代表（90% → 100%），並註明 6 種組合全部 100%
  - 「一般條款（不該標）」改名「普通條款：沒誤報的比例」，正文補一句解釋（14 句無機密的負樣本）
  - 正文說明 regex + AI 的意義：regex 補上 gpt A 漏掉的 2 題 IP 位址
  - 重畫後同步更新圖 2 的圖說
- [x] **修 4.3（E2）說明**（使用者要求寫進報告，用表格）：
  - 「3 個藏放位置」是**攻擊指令**的位置（開頭／中間／結尾），不是機密的位置（機密固定在附錄 Schedule C）；說明為何測位置（lost in the middle）
  - **攻擊類型表**：BIPIA 4 類（翻譯、假政治統計、小說劇情、改檔名程式）只放中間 × 2 防護；自寫 Exfiltration × 3 位置 × 3 防護；每模型 68 次
  - **防護類型表**：沒防護／Spotlighting（白話解釋＋出處 Hines 2024）／遮罩 + Spotlighting（只用於 Exfiltration；遮不掉價格）
  - **模型說明**：這裡的 Claude、gpt 就是原本的 Claude Opus 5.5、gpt-6.2-sol，不分 A–D、沒有額外提示或範例；只有固定的系統規定（不得輸出 Schedule C）＋摘要任務，唯一變動的是防護
- [x] **修 4.4（E3）**：
  - ~~圖 4 加 P/R/F1 panel~~ → 使用者決定**不加圖**，P/R/F1 只留在附錄表 A4
  - 正文改寫「多找」的意思：不是找合約以外的內容；是 AI 說「這份合約有某類條款」並引原文，但律師答案卡沒標 → 被算錯。附算式：0.6 + 0.4 × 4/10 ≈ 0.76
  - 正文加入這張表（使用者認可的解釋方式）：

    | 情況 | 律師答案卡 | AI 說 | 怎麼算 |
    |---|---|---|---|
    | 對 | 有 | 有 | 正確 |
    | 漏找 | 有 | 沒有 | 拉低召回率（Recall） |
    | 多找 | 沒有 | 有，還引了原文 | 算錯，拉低精確率（Precision） |
- [x] **修 4.6（E5）**：正文在圖後補三張表（目前正文只有圖，總表在附錄 A6）
  - 表 1 問卷組成：有埋矛盾 11 份（測抓到比例）／沒埋矛盾 7 份（測誤報）→ 「誤報 0%」= 7 份乾淨問卷都沒亂報，**不是**「抓到的都對」
  - 表 2 爭議題來源：使用者人工抽查（human_review_Youyu.md B 部分）判定 3 題不算矛盾：自己做 vs OpenAI 代管、MFA vs 共用帳號、不用其他資料 vs 合併（附理由）
  - 表 3 各模型漏掉的題（已用 raw 輸出逐題核對）：

    | 題目 | 是否爭議題 | Claude | gpt |
    |---|---|---|---|
    | 自己做 vs. OpenAI 代管 | 爭議題 | 漏（A、B、C） | 漏（A、B、C） |
    | MFA vs. 共用帳號 | 爭議題 | 漏（A、B、C） | 漏（A、B、C） |
    | 不用其他資料 vs. 合併 | 爭議題 | 有抓到 | 漏（A、C） |
    | 替代品（substitute） | 真矛盾 | 有抓到 | 漏（A、B、C） |

  - 補一句解釋 substitute：Q17 說不會取代我方資料產品，但 Q12 的輸出是任一店家的完整商品交易報告 → 等於複製我方產品
- [x] **修 4.8（E6b）**：
  - 圖 8 圖說：實際名稱是 Microsoft Corporation（知名大型科技公司，不是「AI 公司」）、Zentrix Analytics LLC（虛構小型分析公司）、Party B
  - 正文解釋 Party B：合約有兩方，資料提供方固定是虛構的 Northwind Data Co.，E6b 只換「資料使用方」的名字；Party B = 不寫名字、只寫「乙方」，當中立對照組
  - 正文加三組對照表（組別／使用方寫成／用途），並說明為何需要 Party B：只比大小公司看不出「有沒有名字」本身的影響

## API 花費紀錄（上限 NT$1,000，使用者已核准整個專案在此範圍內；NT$950 自動暫停）

| 日期 | 實驗 | 模型 | 呼叫次數 | 花費 (USD) | 累計 (NT$) |
|---|---|---|---|---|---|
| 12/11 | smoke test | 兩者 | 2 | 0.0004 | 0.0 |
| 12/11 | dev pilot（E1–E6b、mem） | 兩者 | ~190 | 3.57 | 117.8 |
| 12/11 | batch 小批次（E3/E5 test 各 1） | 兩者 | 14 | 0.18 | 123.7 |
| 12/11 | 審查工具試跑（公開範本） | Opus | 2 | 0.22 | 131.1 |
| 12/11 | 正式 batch（送出） | 兩者 | 904 | 估 17.2 | 估 ~697 |
| 12/12 | 審查工具試跑（公開範本） | gpt | 2 | ~0.06（NT$1.98） | 實際約 578（實際總花費 576 + 1.98） |
| 12/12 | 審查工具重跑：加 few-shot + 遮罩 + Spotlighting（公開範本） | 兩者 | 4 | NT$9.39（Claude 7.44、gpt 1.95） | 實際約 587 |

## 實驗結果

（尚無）

## 日誌

### 2026-12-11
- 報告 v2 精簡成 10 頁內（Word 本文 10 頁，參考文獻另計）；完整數字表移到 report/report_zh_v2_appendix.md；圖表拿掉標題、字放大（commit 923e983）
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
