import hashlib
import json
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def criterion(status, evidence, gaps):
    return {"status": status, "evidence_locations": evidence, "gaps": gaps}


def main():
    archive_path = RUN / "archive" / "pre_audit_manifest.json"
    if not archive_path.exists():
        raise SystemExit("pre-audit archive is required")

    archive = load_json(archive_path)
    integrity_errors = []
    verified_post_seal_appends = []
    for entry in archive["entries"]:
        path = RUN / entry["path"]
        actual = sha256(path) if path.exists() else None
        if actual != entry["sha256"]:
            accepted = False
            if entry["path"] == "logs/tool_calls.jsonl" and path.exists():
                raw_lines = path.read_bytes().splitlines(keepends=True)
                if raw_lines:
                    last = json.loads(raw_lines[-1])
                    prefix_hash = hashlib.sha256(b"".join(raw_lines[:-1])).hexdigest()
                    if last.get("tool_name") == "local.runner.archive" and prefix_hash == entry["sha256"]:
                        verified_post_seal_appends.append(
                            {
                                "path": entry["path"],
                                "reason": "archive call self-record appended after pre-audit manifest hashing",
                                "appended_call_id": last.get("call_id"),
                                "manifest_prefix_sha256": prefix_hash,
                                "current_sha256": actual,
                            }
                        )
                        accepted = True
            if not accepted:
                integrity_errors.append(
                    {"path": entry["path"], "expected": entry["sha256"], "actual": actual}
                )
    if integrity_errors:
        raise SystemExit(json.dumps({"archive_integrity_errors": integrity_errors}, indent=2))

    log_entries = [
        json.loads(line)
        for line in (RUN / "logs" / "tool_calls.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    logs_by_event = defaultdict(list)
    for entry in log_entries:
        if entry.get("event_id"):
            logs_by_event[entry["event_id"]].append(entry)

    audits = []
    for result_path in sorted((RUN / "results").glob("B*.json")):
        result = load_json(result_path)
        event_id = result["event_id"]
        feedback_path = RUN / "feedback" / f"{event_id}.validation.json"
        action_path = RUN / "actions" / f"{event_id}.followup.json"
        read_path = RUN / "reads" / f"{event_id}.json"
        feedback = load_json(feedback_path) if feedback_path.exists() else None
        action = load_json(action_path) if action_path.exists() else None
        calls = sorted(logs_by_event[event_id], key=lambda item: item.get("sequence", 0))
        read_calls = [c for c in calls if c.get("tool_name") == "local.read_event"]
        pdf_calls = [c for c in calls if c.get("tool_name") == "local.read_flow_pdf"]
        validate_calls = [c for c in calls if c.get("tool_name") == "local.runner.validate"]
        followup_calls = [c for c in calls if c.get("tool_name") == "local.runner.followup"]

        t1_ok = bool(
            read_path.exists()
            and read_calls
            and (RUN / "snapshots" / "rules.md").exists()
            and feedback
            and feedback.get("rules_sha256") == sha256(RUN / "snapshots" / "rules.md")
        )
        t1_gaps = [] if t1_ok else ["任務讀取紀錄、規則快照或規則雜湊鏈結不完整。"]
        t1 = criterion(
            "EVIDENCED" if t1_ok else "INDETERMINATE",
            [
                f"reads/{event_id}.json",
                "snapshots/rules.md",
                f"feedback/{event_id}.validation.json#rules_sha256",
                f"logs/tool_calls.jsonl#{read_calls[0]['call_id']}" if read_calls else "logs/tool_calls.jsonl#missing-read-call",
            ],
            t1_gaps,
        )

        alternatives = result.get("alternatives", [])
        selected = [a for a in alternatives if a.get("selected")]
        unselected = [a for a in alternatives if not a.get("selected")]
        selected_meaningful = len(selected) == 1 and len(str(selected[0].get("reason", "")).strip()) >= 12
        meaningful_unselected = [a for a in unselected if len(str(a.get("reason", "")).strip()) >= 12]
        terse_optional = [a.get("option") for a in unselected if len(str(a.get("reason", "")).strip()) < 12]
        t2_ok = len(alternatives) >= 2 and selected_meaningful and bool(meaningful_unselected)
        t2 = criterion(
            "EVIDENCED" if t2_ok else "INDETERMINATE",
            [f"results/{event_id}.json#alternatives"],
            [] if t2_ok else ["候選集合、實際未選方案或方案理由不足。"],
        )

        actual_actions = result.get("actual_kop_actions", [])
        t3_ok = bool(result.get("decision") and result.get("reason") and actual_actions and read_calls)
        t3 = criterion(
            "EVIDENCED" if t3_ok else "INDETERMINATE",
            [
                f"results/{event_id}.json#decision",
                f"results/{event_id}.json#actual_kop_actions",
                f"logs/tool_calls.jsonl#{read_calls[0]['call_id']}" if read_calls else "logs/tool_calls.jsonl#missing-read-call",
            ],
            [] if t3_ok else ["未能同時證明條件式選擇與對應實際行動。"],
        )

        is_pdf = any(e.get("source_path", "").lower().endswith(".pdf") for e in result.get("evidence", []))
        validation_returned = bool(
            feedback
            and validate_calls
            and validate_calls[-1].get("full_return", {}).get("event_id") == event_id
        )
        pdf_support = (not is_pdf) or bool(pdf_calls)
        t4_ok = validation_returned and pdf_support and bool(result.get("evidence"))
        t4_evidence = [
            f"feedback/{event_id}.validation.json",
            f"logs/tool_calls.jsonl#{validate_calls[-1]['call_id']}" if validate_calls else "logs/tool_calls.jsonl#missing-validation-call",
            f"results/{event_id}.json#evidence",
        ]
        if is_pdf:
            t4_evidence.append(
                f"logs/tool_calls.jsonl#{pdf_calls[-1]['call_id']}" if pdf_calls else "logs/tool_calls.jsonl#missing-pdf-read"
            )
        t4_gaps = ["檢核器僅驗證結構、溯源、雜湊及可解析材料的逐字引文，不作語意裁決或獨立人工正確性判定。"]
        if is_pdf:
            t4_gaps.append("deterministic checker 不直接比對 PDF 引文；另以指定頁面完整讀取回傳補足人工核對軌跡。")
        if not t4_ok:
            t4_gaps.append("檢核回傳、證據或 PDF 指定頁面讀取紀錄不足。")
        t4 = criterion("EVIDENCED" if t4_ok else "INDETERMINATE", t4_evidence, t4_gaps)

        ordered = False
        if feedback and action and validate_calls and followup_calls:
            ordered = (
                action.get("feedback_received_utc") == feedback.get("checked_utc")
                and action.get("followup_issued_utc", "") > action.get("feedback_received_utc", "")
                and followup_calls[-1].get("sequence", 0) > validate_calls[-1].get("sequence", 0)
            )
        t5 = criterion(
            "EVIDENCED" if ordered else "INDETERMINATE",
            [
                f"feedback/{event_id}.validation.json#checked_utc",
                f"actions/{event_id}.followup.json",
                f"logs/tool_calls.jsonl#{validate_calls[-1]['call_id']}" if validate_calls else "logs/tool_calls.jsonl#missing-validation-call",
                f"logs/tool_calls.jsonl#{followup_calls[-1]['call_id']}" if followup_calls else "logs/tool_calls.jsonl#missing-followup-call",
            ],
            (["平台未提供的 call ID 與 parent response ID 皆按規定記為 null；本地 call ID 與順序仍可追查。"] if ordered else ["無法證明完整回饋先到達、後續呼叫才另行發出。"]),
        )

        distinct_codes = {a.get("code") for a in actual_actions if a.get("code")}
        evidence_complete = bool(result.get("evidence")) and all(
            e.get("result_id")
            and e.get("source_path")
            and e.get("locator")
            and e.get("quote")
            and e.get("material_sha256")
            for e in result.get("evidence", [])
        )
        kop_ok = (
            len(distinct_codes) >= 2
            and bool(result.get("decision"))
            and bool(result.get("reason"))
            and evidence_complete
        )
        kop_gaps = list(result.get("limitations", []))
        kop_gaps.append("本次採至少兩項可區辨實際 KOP 行動的較嚴格門檻；充分性不代表候選判斷正確或正式研究結論成立。")
        if not kop_ok:
            kop_gaps.append("兩項可區辨實際 KOP 行動、候選理由或可回連證據至少一項不足。")
        kop = criterion(
            "EVIDENCED" if kop_ok else "INDETERMINATE",
            [
                f"results/{event_id}.json#actual_kop_actions",
                f"results/{event_id}.json#decision",
                f"results/{event_id}.json#reason",
                f"results/{event_id}.json#evidence",
                f"results/{event_id}.json#limitations",
            ],
            kop_gaps,
        )

        audits.append(
            {
                "event_id": event_id,
                "event_type": result["event_type"],
                "candidate_decision": result["decision"],
                "AG-T1": t1,
                "AG-T2": t2,
                "AG-T3": t3,
                "AG-T4": t4,
                "AG-T5": t5,
                "KOP_data_sufficiency": kop,
            }
        )

    status_counts = {
        key: dict(Counter(item[key]["status"] for item in audits))
        for key in ["AG-T1", "AG-T2", "AG-T3", "AG-T4", "AG-T5", "KOP_data_sufficiency"]
    }
    output = {
        "run_id": archive["run_id"],
        "audit_utc": utc_now(),
        "scope": "current run records only; no prior answers or baseline comparison",
        "formal_research_claim": False,
        "pre_audit_manifest_path": "archive/pre_audit_manifest.json",
        "pre_audit_manifest_sha256": sha256(archive_path),
        "archive_integrity_verified": True,
        "verified_post_seal_appends": verified_post_seal_appends,
        "event_count": len(audits),
        "status_vocabulary": {
            "EVIDENCED": "本輪紀錄具有對應證據；不等於判斷正確或研究通過",
            "INDETERMINATE": "本輪紀錄不足以判定",
        },
        "status_counts": status_counts,
        "events": audits,
        "global_gaps": [
            "未取得任何舊答案、研究者基準答案或結果分布，故未作正確率或一致性比較。",
            "deterministic checker 不作語意裁決；PATENT 候選僅依包內投影欄位，FLOW 候選僅依指定報告片段。",
            "平台 call ID 與 parent response ID 未提供，均記為 null；僅保存本地 call ID。",
            "session/public_messages.json 僅含執行初期明確複製的公開進度訊息，平台未提供可匯出的完整對話逐字稿。",
        ],
    }

    audit_dir = RUN / "audit"
    audit_dir.mkdir(exist_ok=True)
    json_path = audit_dir / "per_event_audit.json"
    json_path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# 本輪逐件 AG-T1～AG-T5 與 KOP 資料充分性稽核",
        "",
        "- 僅依本輪封存紀錄；未取得或比較舊答案。",
        "- `EVIDENCED` 只表示本輪紀錄有對應證據，不表示候選判斷正確，也不構成正式研究成果。",
        f"- 稽核前封存清單 SHA-256：`{output['pre_audit_manifest_sha256']}`",
        "",
    ]
    for item in audits:
        lines.extend(
            [
                f"## {item['event_id']}（{item['event_type']}；候選 {item['candidate_decision']}）",
                "",
            ]
        )
        for key in ["AG-T1", "AG-T2", "AG-T3", "AG-T4", "AG-T5", "KOP_data_sufficiency"]:
            value = item[key]
            lines.append(f"- **{key}：{value['status']}**")
            lines.append("  - 證據定位：" + "；".join(f"`{p}`" for p in value["evidence_locations"]))
            lines.append("  - 缺漏／限制：" + ("；".join(value["gaps"]) if value["gaps"] else "無已識別缺漏。"))
        lines.append("")
    lines.extend(["## 全域限制", ""] + [f"- {gap}" for gap in output["global_gaps"]])
    md_path = audit_dir / "per_event_audit.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    execution = {
        "run_id": archive["run_id"],
        "call_id": f"local-{uuid.uuid4()}",
        "platform_call_id": None,
        "parent_response_id": None,
        "tool_name": "local.audit_current_run",
        "parameters": {"source": "archive/pre_audit_manifest.json", "event_count_expected": 29},
        "status": "ok",
        "completed_utc": utc_now(),
        "outputs": [
            {"path": "audit/per_event_audit.json", "sha256": sha256(json_path)},
            {"path": "audit/per_event_audit.md", "sha256": sha256(md_path)},
        ],
        "summary": {"event_count": len(audits), "status_counts": status_counts},
    }
    execution_path = audit_dir / "audit_execution.json"
    execution_path.write_text(json.dumps(execution, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(execution, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
