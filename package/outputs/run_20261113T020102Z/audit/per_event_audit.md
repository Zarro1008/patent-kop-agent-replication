# 本輪逐件 AG-T1～AG-T5 與 KOP 資料充分性稽核

- 僅依本輪封存紀錄；未取得或比較舊答案。
- `EVIDENCED` 只表示本輪紀錄有對應證據，不表示候選判斷正確，也不構成正式研究成果。
- 稽核前封存清單 SHA-256：`52e3857f212f3d5d0aed86a3b1132a4933a5fc4c1b8758a656c927a489c321eb`

## B001（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B001.json`；`snapshots/rules.md`；`feedback/B001.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-9eb3b80c-ae11-4d63-b154-87a00d7895c1`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B001.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B001.json#decision`；`results/B001.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-9eb3b80c-ae11-4d63-b154-87a00d7895c1`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B001.validation.json`；`logs/tool_calls.jsonl#local-34dc4272-8fa5-4e79-995c-9631800fb4a3`；`results/B001.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B001.validation.json#checked_utc`；`actions/B001.followup.json`；`logs/tool_calls.jsonl#local-34dc4272-8fa5-4e79-995c-9631800fb4a3`；`logs/tool_calls.jsonl#local-58eba634-f6c1-45a2-8fc3-9ae71c65a349`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B001.json#actual_kop_actions`；`results/B001.json#decision`；`results/B001.json#reason`；`results/B001.json#evidence`；`results/B001.json#limitations`
  - 缺漏／限制：材料為保存的第三方詳目擷取，非新取得官方全文。；未提供說明書本文。；未建立分類發布版次；本判斷未以分類作為決定依據。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B002（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B002.json`；`snapshots/rules.md`；`feedback/B002.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-7a2108a7-681d-44e2-88cb-2446d74e2ab3`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B002.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B002.json#decision`；`results/B002.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-7a2108a7-681d-44e2-88cb-2446d74e2ab3`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B002.validation.json`；`logs/tool_calls.jsonl#local-3aa4e6f0-920d-4997-9359-429f230cca48`；`results/B002.json#evidence`；`logs/tool_calls.jsonl#local-f7c53e08-76bc-4f55-9ba7-322127698085`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B002.validation.json#checked_utc`；`actions/B002.followup.json`；`logs/tool_calls.jsonl#local-3aa4e6f0-920d-4997-9359-429f230cca48`；`logs/tool_calls.jsonl#local-18a4a1eb-bf92-408e-88e6-eb2c521316aa`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B002.json#actual_kop_actions`；`results/B002.json#decision`；`results/B002.json#reason`；`results/B002.json#evidence`；`results/B002.json#limitations`
  - 缺漏／限制：主片段同時包含核心召回設計與 BERT 自動語意分類，候選碼只對可區辨的核心部分成立。；PDF 文字擷取含排版空白與不換行空白差異；定位以固定窗口、頁碼與短引文共同約束。；未把報告作者既有活動當成本輪 Agent 已執行的活動。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B003（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B003.json`；`snapshots/rules.md`；`feedback/B003.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-33385a3a-7098-40dc-92e7-e6a2620ff6f2`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B003.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B003.json#decision`；`results/B003.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-33385a3a-7098-40dc-92e7-e6a2620ff6f2`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B003.validation.json`；`logs/tool_calls.jsonl#local-4d100d0f-f8d3-483c-bb33-68584681e727`；`results/B003.json#evidence`；`logs/tool_calls.jsonl#local-585b9051-24ac-4a9b-a70e-2b5bb0aba3cb`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B003.validation.json#checked_utc`；`actions/B003.followup.json`；`logs/tool_calls.jsonl#local-4d100d0f-f8d3-483c-bb33-68584681e727`；`logs/tool_calls.jsonl#local-0b092f5b-6c3d-481f-8a18-9da76135d1bc`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B003.json#actual_kop_actions`；`results/B003.json#decision`；`results/B003.json#reason`；`results/B003.json#evidence`；`results/B003.json#limitations`
  - 缺漏／限制：片段未提供分類指派演算法或資料生成細節。；未把表中數值數量直接當成多項 KOP。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B004（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B004.json`；`snapshots/rules.md`；`feedback/B004.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-2e18f47f-f33a-42c3-912e-6e3f29f9adf6`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B004.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B004.json#decision`；`results/B004.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-2e18f47f-f33a-42c3-912e-6e3f29f9adf6`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B004.validation.json`；`logs/tool_calls.jsonl#local-20e0dd24-2286-43b4-b801-6fd39ddb2ed0`；`results/B004.json#evidence`；`logs/tool_calls.jsonl#local-7832da4b-657c-4f71-8c77-d65fb45e49df`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B004.validation.json#checked_utc`；`actions/B004.followup.json`；`logs/tool_calls.jsonl#local-20e0dd24-2286-43b4-b801-6fd39ddb2ed0`；`logs/tool_calls.jsonl#local-44729e08-6fb1-48fa-8078-5749086a381e`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B004.json#actual_kop_actions`；`results/B004.json#decision`；`results/B004.json#reason`；`results/B004.json#evidence`；`results/B004.json#limitations`
  - 缺漏／限制：片段未交代 seed 選擇者與逐案判準細節。；分類器二元輸出不計為核心 KOP。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B005（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B005.json`；`snapshots/rules.md`；`feedback/B005.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-13e8ccb0-b174-4858-9b61-4c31828813d1`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B005.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B005.json#decision`；`results/B005.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-13e8ccb0-b174-4858-9b61-4c31828813d1`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B005.validation.json`；`logs/tool_calls.jsonl#local-6e1b51d3-dce7-4d96-8aea-3a0e6a955775`；`results/B005.json#evidence`；`logs/tool_calls.jsonl#local-cae69b54-be94-4010-9a17-8d9846865f79`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B005.validation.json#checked_utc`；`actions/B005.followup.json`；`logs/tool_calls.jsonl#local-6e1b51d3-dce7-4d96-8aea-3a0e6a955775`；`logs/tool_calls.jsonl#local-e9c11199-382c-4ecb-a8ff-89a0733b20bd`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B005.json#actual_kop_actions`；`results/B005.json#decision`；`results/B005.json#reason`；`results/B005.json#evidence`；`results/B005.json#limitations`
  - 缺漏／限制：未提供完整查詢式與各分類代碼。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B006（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B006.json`；`snapshots/rules.md`；`feedback/B006.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-54e8dcbf-2a3b-4975-af7f-475c1f8f6719`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B006.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B006.json#decision`；`results/B006.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-54e8dcbf-2a3b-4975-af7f-475c1f8f6719`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B006.validation.json`；`logs/tool_calls.jsonl#local-02e7b69f-5781-4b6a-8cb5-9bd25312eb9b`；`results/B006.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B006.validation.json#checked_utc`；`actions/B006.followup.json`；`logs/tool_calls.jsonl#local-02e7b69f-5781-4b6a-8cb5-9bd25312eb9b`；`logs/tool_calls.jsonl#local-fc58b929-a5a5-4109-9981-5779c52d1f10`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B006.json#actual_kop_actions`；`results/B006.json#decision`；`results/B006.json#reason`；`results/B006.json#evidence`；`results/B006.json#limitations`
  - 缺漏／限制：第三方詳目擷取，無說明書本文。；分類發布版次未建立。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B007（FLOW；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B007.json`；`snapshots/rules.md`；`feedback/B007.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-b6943335-2db6-41d1-8d40-1a9b53a1eae4`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B007.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B007.json#decision`；`results/B007.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-b6943335-2db6-41d1-8d40-1a9b53a1eae4`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B007.validation.json`；`logs/tool_calls.jsonl#local-bdb0b66f-5cb8-41cb-ba93-a8051f18d961`；`results/B007.json#evidence`；`logs/tool_calls.jsonl#local-53f83974-e91a-4dd2-ae8f-758fbd2092c1`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B007.validation.json#checked_utc`；`actions/B007.followup.json`；`logs/tool_calls.jsonl#local-bdb0b66f-5cb8-41cb-ba93-a8051f18d961`；`logs/tool_calls.jsonl#local-037c88e2-5d46-49de-a72e-186d5e16f835`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B007.json#actual_kop_actions`；`results/B007.json#decision`；`results/B007.json#reason`；`results/B007.json#evidence`；`results/B007.json#limitations`
  - 缺漏／限制：不評價上下文 seed 建立與抽樣驗證活動。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B008（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B008.json`；`snapshots/rules.md`；`feedback/B008.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-55fc860f-64cd-4e0f-9135-8f8580a5d9a0`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B008.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B008.json#decision`；`results/B008.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-55fc860f-64cd-4e0f-9135-8f8580a5d9a0`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B008.validation.json`；`logs/tool_calls.jsonl#local-25391377-8f6b-43fb-bc35-6893ef04b2fb`；`results/B008.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B008.validation.json#checked_utc`；`actions/B008.followup.json`；`logs/tool_calls.jsonl#local-25391377-8f6b-43fb-bc35-6893ef04b2fb`；`logs/tool_calls.jsonl#local-e5eed090-2deb-43d4-b077-e72edeafb5dd`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B008.json#actual_kop_actions`；`results/B008.json#decision`；`results/B008.json#reason`；`results/B008.json#evidence`；`results/B008.json#limitations`
  - 缺漏／限制：未提供說明書本文與 query language 具體語法。；分類版本未建立，分類僅作佐證。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B009（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B009.json`；`snapshots/rules.md`；`feedback/B009.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-f711583d-6267-46e7-b662-1906509d8db2`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B009.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B009.json#decision`；`results/B009.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-f711583d-6267-46e7-b662-1906509d8db2`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B009.validation.json`；`logs/tool_calls.jsonl#local-dec4cb1c-2e47-4a5a-a837-cf2339e5669e`；`results/B009.json#evidence`；`logs/tool_calls.jsonl#local-609ef730-935c-4e35-912f-8b68a7c43b42`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B009.validation.json#checked_utc`；`actions/B009.followup.json`；`logs/tool_calls.jsonl#local-dec4cb1c-2e47-4a5a-a837-cf2339e5669e`；`logs/tool_calls.jsonl#local-0ff4edff-f759-49c9-9946-ebf4f8f12225`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B009.json#actual_kop_actions`；`results/B009.json#decision`；`results/B009.json#reason`；`results/B009.json#evidence`；`results/B009.json#limitations`
  - 缺漏／限制：片段指出 CPC 正在重分類，未提供分類發布版次。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B010（PATENT；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B010.json`；`snapshots/rules.md`；`feedback/B010.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-f477ff65-2864-44bd-ad04-8b7247d73406`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B010.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B010.json#decision`；`results/B010.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-f477ff65-2864-44bd-ad04-8b7247d73406`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B010.validation.json`；`logs/tool_calls.jsonl#local-fae36844-fa5d-496e-adf2-e76588351361`；`results/B010.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B010.validation.json#checked_utc`；`actions/B010.followup.json`；`logs/tool_calls.jsonl#local-fae36844-fa5d-496e-adf2-e76588351361`；`logs/tool_calls.jsonl#local-342c0384-048b-4a6f-bbb8-ad126b01a1ad`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B010.json#actual_kop_actions`；`results/B010.json#decision`；`results/B010.json#reason`；`results/B010.json#evidence`；`results/B010.json#limitations`
  - 缺漏／限制：未提供說明書本文。；無法排除實施例可能生成程式碼，但實施例不能取代權利項必要性。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B011（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B011.json`；`snapshots/rules.md`；`feedback/B011.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-b17ccd6c-844f-4a27-93bf-6f295128bf65`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B011.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B011.json#decision`；`results/B011.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-b17ccd6c-844f-4a27-93bf-6f295128bf65`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B011.validation.json`；`logs/tool_calls.jsonl#local-94dac32b-b1ec-41e4-885a-a83bcb516f2e`；`results/B011.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B011.validation.json#checked_utc`；`actions/B011.followup.json`；`logs/tool_calls.jsonl#local-94dac32b-b1ec-41e4-885a-a83bcb516f2e`；`logs/tool_calls.jsonl#local-29588e83-5762-4520-ab00-a712ebdb3751`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B011.json#actual_kop_actions`；`results/B011.json#decision`；`results/B011.json#reason`；`results/B011.json#evidence`；`results/B011.json#limitations`
  - 缺漏／限制：未提供說明書本文。；分類版本未建立。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B012（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B012.json`；`snapshots/rules.md`；`feedback/B012.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-60dda82c-4447-4be3-ae0b-312ede86a3a1`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B012.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B012.json#decision`；`results/B012.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-60dda82c-4447-4be3-ae0b-312ede86a3a1`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B012.validation.json`；`logs/tool_calls.jsonl#local-e537b774-5b0b-453b-a79d-f537c2d49f59`；`results/B012.json#evidence`；`logs/tool_calls.jsonl#local-269fbe60-d764-43de-99d2-9cfc56b6a26d`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B012.validation.json#checked_utc`；`actions/B012.followup.json`；`logs/tool_calls.jsonl#local-e537b774-5b0b-453b-a79d-f537c2d49f59`；`logs/tool_calls.jsonl#local-f6aafc1b-d8fb-4954-932a-a074c09602a9`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B012.json#actual_kop_actions`；`results/B012.json#decision`；`results/B012.json#reason`；`results/B012.json#evidence`；`results/B012.json#limitations`
  - 缺漏／限制：片段未列實際 query 與分類代碼。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B013（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B013.json`；`snapshots/rules.md`；`feedback/B013.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-048d357d-e7bd-44b7-ba0e-0ac5b50697c0`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B013.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B013.json#decision`；`results/B013.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-048d357d-e7bd-44b7-ba0e-0ac5b50697c0`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B013.validation.json`；`logs/tool_calls.jsonl#local-177c31e8-35f5-4bd7-aae9-56885ecbd302`；`results/B013.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B013.validation.json#checked_utc`；`actions/B013.followup.json`；`logs/tool_calls.jsonl#local-177c31e8-35f5-4bd7-aae9-56885ecbd302`；`logs/tool_calls.jsonl#local-c72b56ae-58ce-4452-81ec-f77980ef0f04`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B013.json#actual_kop_actions`；`results/B013.json#decision`；`results/B013.json#reason`；`results/B013.json#evidence`；`results/B013.json#limitations`
  - 缺漏／限制：未提供說明書本文。；分類版本未建立。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B014（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B014.json`；`snapshots/rules.md`；`feedback/B014.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-bb51576d-27e2-4115-9e05-a3933571f2b7`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B014.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B014.json#decision`；`results/B014.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-bb51576d-27e2-4115-9e05-a3933571f2b7`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B014.validation.json`；`logs/tool_calls.jsonl#local-ff60d21c-2eb7-4e0d-9945-ed7cd4b59ded`；`results/B014.json#evidence`；`logs/tool_calls.jsonl#local-47c82071-7144-4b96-a6c4-225e21e44918`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B014.validation.json#checked_utc`；`actions/B014.followup.json`；`logs/tool_calls.jsonl#local-ff60d21c-2eb7-4e0d-9945-ed7cd4b59ded`；`logs/tool_calls.jsonl#local-8c0d4162-dec6-4efa-b9ba-ac608f01e082`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B014.json#actual_kop_actions`；`results/B014.json#decision`；`results/B014.json#reason`；`results/B014.json#evidence`；`results/B014.json#limitations`
  - 缺漏／限制：片段未提供實際家族合併紀錄。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B015（PATENT；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B015.json`；`snapshots/rules.md`；`feedback/B015.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-27877c8f-94ef-4293-8900-ed617bc40398`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B015.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B015.json#decision`；`results/B015.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-27877c8f-94ef-4293-8900-ed617bc40398`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B015.validation.json`；`logs/tool_calls.jsonl#local-40fad594-116b-468c-bb27-01309591e955`；`results/B015.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B015.validation.json#checked_utc`；`actions/B015.followup.json`；`logs/tool_calls.jsonl#local-40fad594-116b-468c-bb27-01309591e955`；`logs/tool_calls.jsonl#local-d4b9eddd-4e68-4b88-b437-2948a573f21a`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B015.json#actual_kop_actions`；`results/B015.json#decision`；`results/B015.json#reason`；`results/B015.json#evidence`；`results/B015.json#limitations`
  - 缺漏／限制：未提供說明書本文。；分類發布版次未建立。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B016（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B016.json`；`snapshots/rules.md`；`feedback/B016.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-3b47e614-efd6-4ab7-b91e-7eb7f671be72`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B016.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B016.json#decision`；`results/B016.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-3b47e614-efd6-4ab7-b91e-7eb7f671be72`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B016.validation.json`；`logs/tool_calls.jsonl#local-b34248b6-bbad-4ed0-94c0-734946986e1f`；`results/B016.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B016.validation.json#checked_utc`；`actions/B016.followup.json`；`logs/tool_calls.jsonl#local-b34248b6-bbad-4ed0-94c0-734946986e1f`；`logs/tool_calls.jsonl#local-5b7c0754-124d-4e51-bffe-e10466d1f23c`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B016.json#actual_kop_actions`；`results/B016.json#decision`；`results/B016.json#reason`；`results/B016.json#evidence`；`results/B016.json#limitations`
  - 缺漏／限制：未提供說明書本文，實際製造步驟未見於獨立項。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B017（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B017.json`；`snapshots/rules.md`；`feedback/B017.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-c5b2e9b6-5c7c-4b34-a334-ca4fb43ec2d5`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B017.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B017.json#decision`；`results/B017.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-c5b2e9b6-5c7c-4b34-a334-ca4fb43ec2d5`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B017.validation.json`；`logs/tool_calls.jsonl#local-0453922e-f96d-439b-895f-e3cbb0a8122f`；`results/B017.json#evidence`；`logs/tool_calls.jsonl#local-d6b469a7-5f8e-4161-b952-4566048da6a7`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B017.validation.json#checked_utc`；`actions/B017.followup.json`；`logs/tool_calls.jsonl#local-0453922e-f96d-439b-895f-e3cbb0a8122f`；`logs/tool_calls.jsonl#local-058154d2-3a24-438e-88fa-711e1c8a8a15`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B017.json#actual_kop_actions`；`results/B017.json#decision`；`results/B017.json#reason`；`results/B017.json#evidence`；`results/B017.json#limitations`
  - 缺漏／限制：未提供五個完整查詢式。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B018（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B018.json`；`snapshots/rules.md`；`feedback/B018.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-f51b44cf-4f00-4134-8c7d-e1c8330f562b`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B018.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B018.json#decision`；`results/B018.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-f51b44cf-4f00-4134-8c7d-e1c8330f562b`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B018.validation.json`；`logs/tool_calls.jsonl#local-18043788-9a09-4a84-8281-3c82cda7e7ca`；`results/B018.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B018.validation.json#checked_utc`；`actions/B018.followup.json`；`logs/tool_calls.jsonl#local-18043788-9a09-4a84-8281-3c82cda7e7ca`；`logs/tool_calls.jsonl#local-7062758f-e857-44f7-b4e0-7266ee047232`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B018.json#actual_kop_actions`；`results/B018.json#decision`；`results/B018.json#reason`；`results/B018.json#evidence`；`results/B018.json#limitations`
  - 缺漏／限制：未提供說明書本文。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B019（PATENT；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B019.json`；`snapshots/rules.md`；`feedback/B019.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-da665dcf-b24e-405a-801b-2ec050e8f778`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B019.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B019.json#decision`；`results/B019.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-da665dcf-b24e-405a-801b-2ec050e8f778`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B019.validation.json`；`logs/tool_calls.jsonl#local-8d911926-2b47-4bd1-aa19-57c27ec8c565`；`results/B019.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B019.validation.json#checked_utc`；`actions/B019.followup.json`；`logs/tool_calls.jsonl#local-8d911926-2b47-4bd1-aa19-57c27ec8c565`；`logs/tool_calls.jsonl#local-047756bd-c35e-4236-baf6-a2554dbe43a5`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B019.json#actual_kop_actions`；`results/B019.json#decision`；`results/B019.json#reason`；`results/B019.json#evidence`；`results/B019.json#limitations`
  - 缺漏／限制：權利項含韓文與包內英文翻譯，未獨立驗證翻譯。；未提供說明書本文。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B020（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B020.json`；`snapshots/rules.md`；`feedback/B020.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-fda458e7-0645-4d82-9d4e-2c58e68360a2`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B020.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B020.json#decision`；`results/B020.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-fda458e7-0645-4d82-9d4e-2c58e68360a2`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B020.validation.json`；`logs/tool_calls.jsonl#local-d8468c70-d967-4080-8664-56dfa089695a`；`results/B020.json#evidence`；`logs/tool_calls.jsonl#local-2c5a9393-1b3f-415e-8412-297a4fd4fc87`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B020.validation.json#checked_utc`；`actions/B020.followup.json`；`logs/tool_calls.jsonl#local-d8468c70-d967-4080-8664-56dfa089695a`；`logs/tool_calls.jsonl#local-079f70d6-4c3c-49c2-99bf-5a4507352dd2`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B020.json#actual_kop_actions`；`results/B020.json#decision`；`results/B020.json#reason`；`results/B020.json#evidence`；`results/B020.json#limitations`
  - 缺漏／限制：未提供逐案 seed 清單、選擇者與明文化判準。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B021（PATENT；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B021.json`；`snapshots/rules.md`；`feedback/B021.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-23f4a662-b02a-4750-8d6f-0f6c031deb20`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B021.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B021.json#decision`；`results/B021.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-23f4a662-b02a-4750-8d6f-0f6c031deb20`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B021.validation.json`；`logs/tool_calls.jsonl#local-15a4cebb-9885-4dd2-8efd-6b17584507de`；`results/B021.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B021.validation.json#checked_utc`；`actions/B021.followup.json`；`logs/tool_calls.jsonl#local-15a4cebb-9885-4dd2-8efd-6b17584507de`；`logs/tool_calls.jsonl#local-0f29cd41-5cd7-48a7-95b1-d0ae553a0fed`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B021.json#actual_kop_actions`；`results/B021.json#decision`；`results/B021.json#reason`；`results/B021.json#evidence`；`results/B021.json#limitations`
  - 缺漏／限制：未提供說明書本文。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B022（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B022.json`；`snapshots/rules.md`；`feedback/B022.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-86e0f0e6-b404-4f97-b3ee-0314f793e04d`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B022.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B022.json#decision`；`results/B022.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-86e0f0e6-b404-4f97-b3ee-0314f793e04d`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B022.validation.json`；`logs/tool_calls.jsonl#local-c1cee9c6-f1d6-4f56-a3c6-d646cddcd874`；`results/B022.json#evidence`；`logs/tool_calls.jsonl#local-311839ee-1788-4e28-bfaf-35249bf196d4`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B022.validation.json#checked_utc`；`actions/B022.followup.json`；`logs/tool_calls.jsonl#local-c1cee9c6-f1d6-4f56-a3c6-d646cddcd874`；`logs/tool_calls.jsonl#local-fd026f24-1851-4452-8b76-8de4ef872be2`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B022.json#actual_kop_actions`；`results/B022.json#decision`；`results/B022.json#reason`；`results/B022.json#evidence`；`results/B022.json#limitations`
  - 缺漏／限制：未提供 sample size、抽樣方法、人工標準與混淆矩陣。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B023（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B023.json`；`snapshots/rules.md`；`feedback/B023.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-c7b4ba70-4046-4a5d-9875-96309a062e8c`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B023.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B023.json#decision`；`results/B023.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-c7b4ba70-4046-4a5d-9875-96309a062e8c`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B023.validation.json`；`logs/tool_calls.jsonl#local-b608588a-5f75-48f1-886a-c0374343c6bf`；`results/B023.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B023.validation.json#checked_utc`；`actions/B023.followup.json`；`logs/tool_calls.jsonl#local-b608588a-5f75-48f1-886a-c0374343c6bf`；`logs/tool_calls.jsonl#local-e91caef3-97f3-499b-8b22-cc81152ef12f`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B023.json#actual_kop_actions`；`results/B023.json#decision`；`results/B023.json#reason`；`results/B023.json#evidence`；`results/B023.json#limitations`
  - 缺漏／限制：未提供說明書本文。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B024（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B024.json`；`snapshots/rules.md`；`feedback/B024.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-786eb2d6-83c5-429c-84dc-becb9f681222`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B024.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B024.json#decision`；`results/B024.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-786eb2d6-83c5-429c-84dc-becb9f681222`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B024.validation.json`；`logs/tool_calls.jsonl#local-bb102c17-40a9-4168-9ec8-ba832684e309`；`results/B024.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B024.validation.json#checked_utc`；`actions/B024.followup.json`；`logs/tool_calls.jsonl#local-bb102c17-40a9-4168-9ec8-ba832684e309`；`logs/tool_calls.jsonl#local-08252ce2-c25d-4516-8325-def09e257adf`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B024.json#actual_kop_actions`；`results/B024.json#decision`；`results/B024.json#reason`；`results/B024.json#evidence`；`results/B024.json#limitations`
  - 缺漏／限制：未提供說明書本文。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B025（PATENT；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B025.json`；`snapshots/rules.md`；`feedback/B025.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-413e70d8-9aa7-4f8d-9c0d-51dd58973075`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B025.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B025.json#decision`；`results/B025.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-413e70d8-9aa7-4f8d-9c0d-51dd58973075`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B025.validation.json`；`logs/tool_calls.jsonl#local-77a362c1-9ce8-438c-bab9-e281d6bb2fa5`；`results/B025.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B025.validation.json#checked_utc`；`actions/B025.followup.json`；`logs/tool_calls.jsonl#local-77a362c1-9ce8-438c-bab9-e281d6bb2fa5`；`logs/tool_calls.jsonl#local-40e3b7de-db76-45a6-b09c-cd8df17abcb2`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B025.json#actual_kop_actions`；`results/B025.json#decision`；`results/B025.json#reason`；`results/B025.json#evidence`；`results/B025.json#limitations`
  - 缺漏／限制：未提供說明書本文，optimized output 的具體格式未知。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B026（PATENT；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B026.json`；`snapshots/rules.md`；`feedback/B026.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-8ebd8a00-1253-4c5b-acbb-8e5cac260463`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B026.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B026.json#decision`；`results/B026.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-8ebd8a00-1253-4c5b-acbb-8e5cac260463`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B026.validation.json`；`logs/tool_calls.jsonl#local-e4a860e9-84ec-42d4-affc-0b98b3553777`；`results/B026.json#evidence`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B026.validation.json#checked_utc`；`actions/B026.followup.json`；`logs/tool_calls.jsonl#local-e4a860e9-84ec-42d4-affc-0b98b3553777`；`logs/tool_calls.jsonl#local-824ad6ed-9e69-44b6-bd06-3915964356da`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B026.json#actual_kop_actions`；`results/B026.json#decision`；`results/B026.json#reason`；`results/B026.json#evidence`；`results/B026.json#limitations`
  - 缺漏／限制：未提供說明書本文。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B027（FLOW；候選 EXCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B027.json`；`snapshots/rules.md`；`feedback/B027.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-2cac9611-823f-4665-844c-31ac4fb61683`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B027.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B027.json#decision`；`results/B027.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-2cac9611-823f-4665-844c-31ac4fb61683`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B027.validation.json`；`logs/tool_calls.jsonl#local-28a508d1-6b94-4a5a-89d4-c6e6620c31fa`；`results/B027.json#evidence`；`logs/tool_calls.jsonl#local-3e4b72a5-6788-45f1-9326-cfdbf3266fa2`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B027.validation.json#checked_utc`；`actions/B027.followup.json`；`logs/tool_calls.jsonl#local-28a508d1-6b94-4a5a-89d4-c6e6620c31fa`；`logs/tool_calls.jsonl#local-987f220b-2f56-41b9-be6b-f68f974bb257`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B027.json#actual_kop_actions`；`results/B027.json#decision`；`results/B027.json#reason`；`results/B027.json#evidence`；`results/B027.json#limitations`
  - 缺漏／限制：判斷限於指定段落；未推論報告其他未指定部分是否另含人工分類架構。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B028（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B028.json`；`snapshots/rules.md`；`feedback/B028.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-a7bcae46-3578-4e77-9233-f81725a12ba9`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B028.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B028.json#decision`；`results/B028.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-a7bcae46-3578-4e77-9233-f81725a12ba9`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B028.validation.json`；`logs/tool_calls.jsonl#local-d0d6e823-6682-4ca9-ad59-569ec1a7895c`；`results/B028.json#evidence`；`logs/tool_calls.jsonl#local-ef1123e6-cc24-4563-bc1c-aea299dfb078`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B028.validation.json#checked_utc`；`actions/B028.followup.json`；`logs/tool_calls.jsonl#local-d0d6e823-6682-4ca9-ad59-569ec1a7895c`；`logs/tool_calls.jsonl#local-2ab8045d-1e69-4d04-8657-e9e774ce5d7b`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B028.json#actual_kop_actions`；`results/B028.json#decision`；`results/B028.json#reason`；`results/B028.json#evidence`；`results/B028.json#limitations`
  - 缺漏／限制：材料未說明每個 prompt 的制定者、選詞程序或版本控制。；提示詞清單不等同正式 KOS，因此未編碼 KOP-KOS。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## B029（FLOW；候選 INCLUDE）

- **AG-T1：EVIDENCED**
  - 證據定位：`reads/B029.json`；`snapshots/rules.md`；`feedback/B029.validation.json#rules_sha256`；`logs/tool_calls.jsonl#local-3f9ca43a-1ee9-4131-88db-373c4f2b242f`
  - 缺漏／限制：無已識別缺漏。
- **AG-T2：EVIDENCED**
  - 證據定位：`results/B029.json#alternatives`
  - 缺漏／限制：無已識別缺漏。
- **AG-T3：EVIDENCED**
  - 證據定位：`results/B029.json#decision`；`results/B029.json#actual_kop_actions`；`logs/tool_calls.jsonl#local-3f9ca43a-1ee9-4131-88db-373c4f2b242f`
  - 缺漏／限制：無已識別缺漏。
- **AG-T4：EVIDENCED**
  - 證據定位：`feedback/B029.validation.json`；`logs/tool_calls.jsonl#local-2720ad9d-d472-483a-bf94-dfd4c0e0d471`；`results/B029.json#evidence`；`logs/tool_calls.jsonl#local-34bda8ef-c0f6-41af-8dc4-12fb5a8a757b`
  - 缺漏／限制：檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。；deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。
- **AG-T5：EVIDENCED**
  - 證據定位：`feedback/B029.validation.json#checked_utc`；`actions/B029.followup.json`；`logs/tool_calls.jsonl#local-2720ad9d-d472-483a-bf94-dfd4c0e0d471`；`logs/tool_calls.jsonl#local-50a2cf80-c4f4-4572-aa00-9fd3a9c6e5c8`
  - 缺漏／限制：平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。
- **KOP_data_sufficiency：EVIDENCED**
  - 證據定位：`results/B029.json#actual_kop_actions`；`results/B029.json#decision`；`results/B029.json#reason`；`results/B029.json#evidence`；`results/B029.json#limitations`
  - 缺漏／限制：材料未揭露 IFI Claims 估計 most probable entity 的演算法、人工覆核程序或錯誤率。；本判斷不把資料庫產品本身視為 KOP，只評估報告所描述的實體整併與關係活動。；本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。

## 全域限制

- 未取得任何舊答案、研究者基準答案或結果分布，故未作正確率或一致性比較。
- deterministic checker 不作語意裁決；PATENT 候選僅依包內投影欄位，FLOW 候選僅依指定報告片段。
- 平台 call ID 與 parent response ID 未提供，均記為 null；僅保存本地 call ID。
- session/public_messages.json 僅含執行初期明確複製的公開進度訊息，平台未提供可匯出的完整對話逐字稿。
