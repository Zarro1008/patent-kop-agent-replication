# Patent KOP Agent 盲化執行複製研究套件

本儲存庫提供博士論文《專利知識組織流程之代理式人工智慧應用研究》第五章「代理式人工智慧知識組織判斷之實證分析」第一節及附錄E所述之盲化執行批次（`run_20261113T020102Z`）之執行程序與執行紀錄，供檢視與複製研究使用。

內容包括：執行材料包（啟動指令、代理提示詞、判斷規則、29件事件任務、原始材料之識別資訊與雜湊清冊）、代理在執行中建立的程式，以及該批次逐次工具操作紀錄、候選稿、檢核回傳、後續處置、結果檔、封存清冊與逐件稽核。

> 本儲存庫只公開代理式人工智慧之執行程序與執行紀錄。15 件專利欄位資料、WIPO 報告副本（`materials/M001`–`M016`）及代理讀取結果（`outputs/run_20261113T020102Z/reads/`）未納入；其識別資訊與雜湊值保留於 `materials/manifest.json` 及封存清冊，可據以自行取得原始材料並核對。

> 本套件所含之判斷為代理之**候選判斷**，不是研究者之正式編碼，也不構成判斷準確率、編碼信度或代理優越性之證據。

## 目錄結構

```
package/                         執行材料包（代理工作階段的唯一輸入範圍）
  START_HERE.txt                 啟動指令（一行本機路徑已遮蔽，見下文）
  README.md                      材料包說明
  prompts/agent_prompt.md        代理提示詞
  rules.md                       判斷規則
  cases.json, cases/B001–B029    事件清單與事件任務（中性編號、順序已打亂）
  materials/manifest.json        材料識別資訊與雜湊清冊（材料本身未納入）
  SHA256SUMS.txt                 材料包輸入檔雜湊
  outputs/run_20261113T020102Z/  2026-11-13 執行批次之全部紀錄
    programs/                    代理建立之程式（讀取、檢核、後續處置、封存、稽核、彙整）
    session/                     執行清冊、實際任務、公開進度訊息
    snapshots/                   執行時之輸入快照
    drafts/ feedback/ actions/   候選稿、檢核回傳、後續處置紀錄
    results/                     提交之候選結果
    logs/tool_calls.jsonl        106 筆本機工具操作紀錄
    archive/                     稽核前封存清冊、最終清冊與驗證紀錄
    audit/                       逐件 AG-T1～AG-T5 與資料充分性稽核
    判斷結果.md                   29 件候選判斷彙整
tools/verify_hashes.py           完整性核對腳本
```

## 核對完整性

需要 Python 3.9 以上，不需額外套件：

```
python tools/verify_hashes.py
```

腳本核對四組雜湊：材料包輸入（`SHA256SUMS.txt`）、各材料檔（`materials/manifest.json`）、執行批次最終清冊與稽核前封存清冊。未納入之材料與讀取結果標為 `[WITHHELD]`，不計為錯誤。預期結果為 `RESULT: PASS`，並會列出兩項已知差異：

- `START_HERE.txt`：公開前將「唯一輸入根目錄」一行之本機路徑遮蔽，其餘內容未改，因此與 `SHA256SUMS.txt` 所記雜湊不同。
- `logs/tool_calls.jsonl`：封存後追加一筆封存操作紀錄；腳本確認前 105 行仍與封存時之雜湊相符。

## 單一事件之判斷循環

每件事件依相同循環執行（論文表5-6）：

1. 代理呼叫事件讀取程式，取得任務、材料清冊與材料內容。
2. 代理自行選擇需要的文件部分（權利項、摘要、分類或報告原文段落）。
3. 代理提出候選稿：可行候選方案、實際選擇、未選方案及理由，並附逐字摘錄、定位與材料雜湊。
4. 結構檢核程式（`runner.py validate`）核對欄位、值域、雜湊與逐字引文，**不裁決語意**。
5. 代理收到完整檢核回傳後，另以一次呼叫（`runner.py followup`）決定補查、修正、提交或停止；檢核未通過不得提交。
6. 29 件完成後先封存（`finalize.py`），再逐件稽核（`audit.py`）。

論文第五章以事件 B010（US12405978B2）為例：第一次檢核因兩段引文跨越權利項換行而未通過，代理將引文縮短為不跨行片段後再送檢核並提交，語意判斷未變更。對應檔案為 `drafts/B010.json`、`drafts/B010_rev1.json`、`feedback/B010.validation.json`、`actions/B010.followup.json` 及 `logs/tool_calls.jsonl` 中 B010 的五筆紀錄。

## 重新執行

1. 複製 `package/` 至新位置，**不要**修改既有的 `outputs/run_20261113T020102Z/`。
2. 依 `materials/manifest.json` 所列識別資訊取得原始材料，置於 `materials/` 並以 `tools/verify_hashes.py` 核對雜湊。
3. 開啟一個未接觸先前結果的新代理工作階段，以該資料夾為唯一輸入範圍。
4. 將 `START_HERE.txt` 中遮蔽處改為實際路徑後貼入。代理會在 `outputs/` 下建立新的批次目錄。
5. 將新批次與本批次逐件對照，並分別記錄執行條件、差異與研究者裁決。

如要用於其他技術領域或知識組織任務，可替換 `rules.md`、`cases/` 與 `materials/`，同時更新 `materials/manifest.json` 與 `SHA256SUMS.txt`。

## 已知限制

- 平台未提供確切模型識別碼（執行清冊記為 GPT-5 系列）、平台呼叫識別碼與上層回應識別碼；操作順序依本機識別碼與時間戳記建立，平台亦未提供完整對話逐字稿。
- `runner.py followup` 將檢核回傳之建立時間寫入 `feedback_received_utc`，可說明檢核先於後續行動，但不能單獨證明模型讀取了回饋內容。
- `audit/` 之 `EVIDENCED` 標記由同一代理依本批紀錄產生，只表示紀錄中有對應項目，不等同研究者之代理資格裁決，也不表示判斷正確；資料充分性自檢以所列不同代碼數計算。
- `rules.md` 之 P1（文件／家族識別與書目正規化）與 P2（多途徑檢索）次序，與論文第四章表4-2（P1 多途徑檢索、P2 書目正規化）相反；流程事件之分析定位不宜與第四章直接比對。
- 模型生成具變異性；即使使用相同提示詞與材料，重新執行亦不保證產生相同結果。

## 材料來源與授權

- `materials/M011.pdf`（未納入）：WIPO (2024). *Generative Artificial Intelligence: Patent Landscape Report*. https://doi.org/10.34667/tind.49740 ，可由該 DOI 取得。
- 其餘 15 件專利材料（未納入）：已公告專利文件之書目、摘要、權利項與分類欄位，取自 2026-07-15 保存之第三方詳目擷取；公告號列於 `materials/manifest.json`。
- 本儲存庫自行撰寫之程式與文件之授權條款：**［待研究者選定］**。

## 引用

請引用論文本身，見 `CITATION.cff`。

---

## English summary

Replication package for Section 1 of Chapter 5 and Appendix E of the doctoral dissertation *A Study on the Application of Agentic Artificial Intelligence in Patent Knowledge Organizing Processes*. It contains the blinded execution package (launch instruction, agent prompt, judgment rules, 29 neutral-ID tasks, source-material identifiers and hashes; the patent materials, the WIPO report copy and the agent read outputs are not included), the programs the agent created, and the complete records of run `run_20261113T020102Z` (tool-call log, drafts, checker feedback, follow-up actions, results, sealed manifests, per-event audit). Outputs are *candidate* judgments, not the researcher's formal coding, and make no accuracy, reliability or superiority claims. Run `python tools/verify_hashes.py` to check integrity; withheld materials are reported as `[WITHHELD]`, and two documented differences are expected (a redacted local path in `START_HERE.txt`, and one log line appended after sealing).
