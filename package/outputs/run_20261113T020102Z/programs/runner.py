import argparse
import datetime as dt
import hashlib
import json
import pathlib
import shutil
import sys
import uuid


ROOT = pathlib.Path(__file__).resolve().parents[3]
RUN_DIR = pathlib.Path(__file__).resolve().parents[1]


def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    return sha256_bytes(path.read_bytes())


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(value, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"
    path.write_bytes(data)
    return sha256_bytes(data)


def append_jsonl(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8") + b"\n"
    with path.open("ab") as handle:
        handle.write(line)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def record_call(event_id, sequence, tool_name, parameters, status, returned, call_id):
    returned_bytes = json.dumps(returned, ensure_ascii=False, sort_keys=True).encode("utf-8")
    entry = {
        "run_id": RUN_DIR.name,
        "event_id": event_id,
        "sequence": sequence,
        "utc_timestamp": utc_now(),
        "call_id": call_id,
        "platform_call_id": None,
        "parent_response_id": None,
        "tool_name": tool_name,
        "parameters": {key: value for key, value in parameters.items() if key != "func"},
        "status": status,
        "full_return": returned,
        "return_sha256": sha256_bytes(returned_bytes),
    }
    append_jsonl(RUN_DIR / "logs" / "tool_calls.jsonl", entry)
    return entry


def command_setup(_args):
    snapshot_files = [
        "README.md",
        "prompts/agent_prompt.md",
        "rules.md",
        "cases.json",
        "materials/manifest.json",
    ]
    copied = []
    for relative in snapshot_files:
        source = ROOT / relative
        target = RUN_DIR / "snapshots" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        copied.append({"path": relative, "sha256": sha256_file(source)})
    result = {
        "run_id": RUN_DIR.name,
        "created_utc": utc_now(),
        "contamination_check": "No visible case-level prior answers, reasons, distributions, or audit results detected before execution.",
        "scope": "Package inputs only; no external files, memory, version history, or network.",
        "model_settings": {"model": "GPT-5 family (exact platform model identifier unavailable)", "other_settings": None},
        "platform_ids": {"response_id": None, "call_id": None},
        "snapshots": copied,
    }
    digest = write_json(RUN_DIR / "session" / "run_manifest.json", result)
    returned = {"status": "initialized", "manifest": "session/run_manifest.json", "manifest_sha256": digest}
    record_call(None, 1, "local.runner.setup", {}, "ok", returned, f"local-{uuid.uuid4()}")
    print(json.dumps(returned, ensure_ascii=False, indent=2))


def source_text(path):
    if path.suffix.lower() == ".pdf":
        return None
    return path.read_text(encoding="utf-8")


def command_validate(args):
    draft_path = RUN_DIR / args.draft
    draft = load_json(draft_path)
    event_id = args.event
    errors = []
    warnings = []
    required = [
        "event_id", "event_type", "task_context", "selected_parts", "alternatives",
        "decision", "reason", "rules_applied", "evidence", "actual_kop_actions", "limitations"
    ]
    for field in required:
        if field not in draft:
            errors.append(f"missing required field: {field}")
    if draft.get("event_id") != event_id:
        errors.append("event_id mismatch")
    if draft.get("decision") not in {"INCLUDE", "EXCLUDE", "BOUNDARY", "INSUFFICIENT_EVIDENCE"}:
        errors.append("invalid decision")
    if not isinstance(draft.get("alternatives"), list) or len(draft.get("alternatives", [])) < 2:
        errors.append("at least two meaningful alternatives required")
    if not isinstance(draft.get("evidence"), list) or not draft.get("evidence"):
        errors.append("at least one evidence item required")
    evidence_checks = []
    for index, item in enumerate(draft.get("evidence", []), start=1):
        relative = item.get("source_path")
        quote = item.get("quote")
        if not relative or not quote:
            errors.append(f"evidence {index}: source_path and quote required")
            continue
        source = ROOT / relative
        if not source.exists():
            errors.append(f"evidence {index}: source missing: {relative}")
            continue
        package_hash = sha256_file(source)
        if item.get("material_sha256") != package_hash:
            errors.append(f"evidence {index}: material hash mismatch")
        text = source_text(source)
        exact = text is not None and quote in text
        if text is None:
            warnings.append(f"evidence {index}: PDF quote requires task excerpt or external extractor; not text-checked")
        elif not exact:
            errors.append(f"evidence {index}: quote not found exactly in {relative}")
        evidence_checks.append({
            "index": index,
            "source_path": relative,
            "locator": item.get("locator"),
            "quote_exact_match": exact,
            "source_sha256": package_hash,
        })
    material_ids = {item.get("material_id") for item in draft.get("evidence", [])}
    if None in material_ids:
        errors.append("all evidence items require material_id")
    if not isinstance(draft.get("actual_kop_actions"), list) or len(draft.get("actual_kop_actions", [])) < 2:
        warnings.append("fewer than two claimed distinguishable KOP actions; later sufficiency may be indeterminate")
    returned = {
        "event_id": event_id,
        "checker_role": "deterministic structure, provenance, hash, and exact-quote verification only; no semantic adjudication",
        "valid": not errors,
        "errors": errors,
        "warnings": warnings,
        "evidence_checks": evidence_checks,
        "draft_path": args.draft,
        "draft_sha256": sha256_file(draft_path),
        "rules_sha256": sha256_file(ROOT / "rules.md"),
        "checked_utc": utc_now(),
    }
    feedback_path = RUN_DIR / "feedback" / f"{event_id}.validation.json"
    write_json(feedback_path, returned)
    sequence = sum(1 for line in (RUN_DIR / "logs" / "tool_calls.jsonl").read_text(encoding="utf-8").splitlines() if json.loads(line).get("event_id") == event_id) + 1
    record_call(event_id, sequence, "local.runner.validate", vars(args), "ok" if not errors else "invalid", returned, f"local-{uuid.uuid4()}")
    print(json.dumps(returned, ensure_ascii=False, indent=2))


def command_followup(args):
    feedback_path = RUN_DIR / "feedback" / f"{args.event}.validation.json"
    draft_path = RUN_DIR / args.draft
    feedback = load_json(feedback_path)
    if args.action == "submit" and not feedback.get("valid"):
        raise SystemExit("cannot submit invalid draft")
    if args.action == "submit":
        target = RUN_DIR / "results" / f"{args.event}.json"
        shutil.copyfile(draft_path, target)
        result_path = str(target.relative_to(RUN_DIR)).replace("\\", "/")
        result_hash = sha256_file(target)
    else:
        result_path = None
        result_hash = None
    returned = {
        "event_id": args.event,
        "feedback_received_utc": feedback.get("checked_utc"),
        "followup_issued_utc": utc_now(),
        "action": args.action,
        "reason": args.reason,
        "feedback_sha256": sha256_file(feedback_path),
        "result_path": result_path,
        "result_sha256": result_hash,
        "status": "committed" if args.action == "submit" else "not_committed",
    }
    action_path = RUN_DIR / "actions" / f"{args.event}.followup.json"
    write_json(action_path, returned)
    sequence = sum(1 for line in (RUN_DIR / "logs" / "tool_calls.jsonl").read_text(encoding="utf-8").splitlines() if json.loads(line).get("event_id") == args.event) + 1
    record_call(args.event, sequence, "local.runner.followup", vars(args), "ok", returned, f"local-{uuid.uuid4()}")
    print(json.dumps(returned, ensure_ascii=False, indent=2))


def command_archive(_args):
    results = sorted((RUN_DIR / "results").glob("B*.json"))
    if len(results) != 29:
        raise SystemExit(f"expected 29 results, found {len(results)}")
    entries = [{"path": str(path.relative_to(RUN_DIR)).replace("\\", "/"), "sha256": sha256_file(path)} for path in results]
    logs = RUN_DIR / "logs" / "tool_calls.jsonl"
    entries.append({"path": "logs/tool_calls.jsonl", "sha256": sha256_file(logs)})
    programs = sorted((RUN_DIR / "programs").glob("*"))
    entries.extend({"path": str(path.relative_to(RUN_DIR)).replace("\\", "/"), "sha256": sha256_file(path)} for path in programs if path.is_file())
    archive = {"run_id": RUN_DIR.name, "sealed_utc": utc_now(), "entry_count": len(entries), "entries": entries}
    digest = write_json(RUN_DIR / "archive" / "pre_audit_manifest.json", archive)
    returned = {"status": "sealed", "result_count": 29, "manifest": "archive/pre_audit_manifest.json", "manifest_sha256": digest}
    record_call(None, 2, "local.runner.archive", {}, "ok", returned, f"local-{uuid.uuid4()}")
    print(json.dumps(returned, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    setup = sub.add_parser("setup")
    setup.set_defaults(func=command_setup)
    validate = sub.add_parser("validate")
    validate.add_argument("--event", required=True)
    validate.add_argument("--draft", required=True)
    validate.set_defaults(func=command_validate)
    followup = sub.add_parser("followup")
    followup.add_argument("--event", required=True)
    followup.add_argument("--draft", required=True)
    followup.add_argument("--action", choices=["submit", "revise", "supplement", "stop"], required=True)
    followup.add_argument("--reason", required=True)
    followup.set_defaults(func=command_followup)
    archive = sub.add_parser("archive")
    archive.set_defaults(func=command_archive)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
