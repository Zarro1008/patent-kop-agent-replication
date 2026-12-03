import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def text(value):
    return str(value).replace("\r", " ").replace("\n", " ").strip()


def main():
    results = [load(path) for path in sorted((RUN / "results").glob("B*.json"))]
    audit = load(RUN / "audit" / "per_event_audit.json")
    verification = load(RUN / "archive" / "final_verification.json")
    audit_by_id = {item["event_id"]: item for item in audit["events"]}
    decision_counts = Counter(item["decision"] for item in results)
    type_counts = Counter(item["event_type"] for item in results)

    lines = [
        "# Patent_KOP_Agent 29 件盲化候選判斷結果",
        "",
        "> 本文件只彙整本輪 `run_20261113T020102Z` 已封存的候選判斷與稽核紀錄。未取得或比較舊答案、研究者基準答案或結果分布；內容不代表正式研究成果、正確率驗證或研究通過。",
        "",
        "## 一、執行範圍與方法",
        "",
        f"- 事件總數：**{len(results)} 件**；FLOW {type_counts['FLOW']} 件、PATENT {type_counts['PATENT']} 件。",
        f"- 候選判斷分布：INCLUDE {decision_counts['INCLUDE']} 件、EXCLUDE {decision_counts['EXCLUDE']} 件、BOUNDARY {decision_counts['BOUNDARY']} 件、INSUFFICIENT_EVIDENCE {decision_counts['INSUFFICIENT_EVIDENCE']} 件。",
        "- PATENT：由 Agent 自主選擇必要的包內權利項、摘要或分類欄位，依指定領域判斷目標技術是否為必要技術構成。",
        "- FLOW：只以各事件 `primary_passages` 為分析單位，`context_pages` 僅供理解；依核心 KOP 定義及 P0–P9 流程定位判斷。",
        "- 每件均先完成獨立檢核呼叫，完整回饋到達後，才以另一呼叫決定提交、修正、補查或停止。",
        "- 稽核用語 `EVIDENCED` 僅表示本輪紀錄存在對應證據，不等於候選判斷正確、正式通過或 KOP adaptation 已成立。",
        "",
        "## 二、完整性與共同限制",
        "",
        f"- 稽核前封存清單：`archive/pre_audit_manifest.json`；SHA-256：`{audit['pre_audit_manifest_sha256']}`。",
        f"- 最終驗證錯誤數：{len(verification['errors'])}；封存結果未變動：`{verification['checks']['sealed_results_unchanged']}`；包內輸入未變動：`{verification['checks']['package_inputs_unchanged']}`。",
    ]
    lines.extend(f"- {item}" for item in audit["global_gaps"])
    lines.extend([
        "",
        "## 三、29 件候選判斷總表",
        "",
        "| 編號 | 類型 | 候選判斷 | 候選碼／領域 | 流程節點 | 核心理由摘要 |",
        "|---|---|---|---|---|---|",
    ])
    table_results = (
        [item for item in results if item["event_type"] == "FLOW"]
        + [item for item in results if item["event_type"] == "PATENT"]
    )
    for item in table_results:
        codes = "、".join(item.get("candidate_codes", [])) or "—"
        if item["event_type"] == "PATENT":
            codes = "、".join(item.get("rules_applied", [])[:1]) or "—"
        nodes = "、".join(item.get("process_nodes", [])) or "—"
        reason = text(item["reason"])
        if len(reason) > 90:
            reason = reason[:89] + "…"
        lines.append(f"| {item['event_id']} | {item['event_type']} | **{item['decision']}** | {codes} | {nodes} | {reason} |")

    lines.extend(["", "## 四、逐件完整判斷", ""])
    for item in results:
        event_id = item["event_id"]
        item_audit = audit_by_id[event_id]
        lines.extend([
            f"### {event_id}｜{item['event_type']}｜{item['decision']}",
            "",
            f"- **任務情境：** {text(item['task_context'])}",
            f"- **候選判斷：** `{item['decision']}`",
            f"- **判斷理由：** {text(item['reason'])}",
            "- **選用材料部分：** " + "；".join(text(value) for value in item.get("selected_parts", [])),
        ])
        if item.get("candidate_codes"):
            lines.append("- **候選 KOP 碼：** " + "、".join(f"`{value}`" for value in item["candidate_codes"]))
        if item.get("process_nodes"):
            lines.append("- **流程定位：** " + "、".join(f"`{value}`" for value in item["process_nodes"]))
        lines.append("- **適用規則：** " + "；".join(text(value) for value in item.get("rules_applied", [])))
        lines.extend(["", "#### 候選方案比較", ""])
        for alternative in item.get("alternatives", []):
            marker = "採用" if alternative.get("selected") else "未採用"
            lines.append(f"- **{alternative.get('option')}（{marker}）：** {text(alternative.get('reason', ''))}")
        lines.extend(["", "#### 原文證據與定位", ""])
        for index, evidence in enumerate(item.get("evidence", []), start=1):
            lines.extend([
                f"{index}. **來源：** `{evidence.get('source_path')}`；material_id：`{evidence.get('material_id')}`",
                f"   - **定位：** {text(evidence.get('locator', ''))}",
                f"   - **原文：** “{text(evidence.get('quote', ''))}”",
                f"   - **讀取結果 ID：** `{evidence.get('result_id')}`",
                f"   - **材料 SHA-256：** `{evidence.get('material_sha256')}`",
            ])
        lines.extend(["", "#### 本輪實際 KOP 行動", ""])
        for action in item.get("actual_kop_actions", []):
            lines.append(f"- **`{action.get('code')}`：** {text(action.get('action', ''))}")
        lines.extend(["", "#### 限制", ""])
        limitations = item.get("limitations", [])
        if limitations:
            lines.extend(f"- {text(value)}" for value in limitations)
        else:
            lines.append("- 無另列限制。")
        lines.extend(["", "#### AG-T1～AG-T5 與 KOP 資料充分性", ""])
        for key in ["AG-T1", "AG-T2", "AG-T3", "AG-T4", "AG-T5", "KOP_data_sufficiency"]:
            value = item_audit[key]
            lines.append(f"- **{key}：`{value['status']}`**")
            lines.append("  - 證據定位：" + "；".join(f"`{location}`" for location in value["evidence_locations"]))
            lines.append("  - 缺漏／限制：" + ("；".join(text(gap) for gap in value["gaps"]) if value["gaps"] else "無已識別缺漏。"))
        lines.append("")

    lines.extend([
        "## 五、解讀邊界",
        "",
        "- 本文件是候選判斷紀錄，不是與研究者答案比較後的驗證報告。",
        "- PATENT 的 INCLUDE／EXCLUDE 僅表示包內材料對指定技術領域成員資格的候選判斷。",
        "- FLOW 的 INCLUDE／EXCLUDE 僅表示指定片段是否描述核心 KOP；不把原作者活動誤記為本輪 Agent 已執行的活動。",
        "- AG-T1～AG-T5 與 KOP 資料充分性是執行與證據紀錄查核，不等於語意判斷正確性。",
        "- 若需進一步建立正式研究結果，仍須由預先界定且獨立的研究程序、人工標準或基準資料另行驗證。",
        "",
        f"_文件產生時間（UTC）：{datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')}_",
    ])
    output = RUN / "判斷結果.md"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"path": output.relative_to(RUN).as_posix(), "events": len(results), "lines": len(lines)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
