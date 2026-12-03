import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def main():
    errors = []
    archive = load(RUN / "archive" / "pre_audit_manifest.json")
    for entry in archive["entries"]:
        if entry["path"].startswith("results/"):
            actual = sha256(RUN / entry["path"])
            if actual != entry["sha256"]:
                errors.append(f"sealed result changed: {entry['path']}")

    for name in ["README.md", "rules.md", "cases.json"]:
        if sha256(ROOT / name) != sha256(RUN / "snapshots" / name):
            errors.append(f"input changed after snapshot: {name}")

    cases = load(ROOT / "cases.json")
    descriptors = cases["event_order"] if isinstance(cases, dict) and "event_order" in cases else cases
    for descriptor in descriptors:
        event_id = descriptor if isinstance(descriptor, str) else descriptor["event_id"]
        task_file = f"cases/{event_id}.json" if isinstance(descriptor, str) else descriptor["task_file"]
        read = load(RUN / "reads" / f"{event_id}.json")
        if sha256(ROOT / task_file) != read["task_sha256"]:
            errors.append(f"task changed after read: {task_file}")

    material_manifest = load(ROOT / "materials" / "manifest.json")
    materials = material_manifest["materials"] if isinstance(material_manifest, dict) and "materials" in material_manifest else material_manifest
    for item in materials:
        if sha256(ROOT / item["path"]) != item["package_sha256"]:
            errors.append(f"material hash mismatch: {item['path']}")

    result_paths = sorted((RUN / "results").glob("B*.json"))
    results = [load(path) for path in result_paths]
    audit = load(RUN / "audit" / "per_event_audit.json")
    checks = {
        "result_count_29": len(results) == 29,
        "flow_count_14": sum(r["event_type"] == "FLOW" for r in results) == 14,
        "patent_count_15": sum(r["event_type"] == "PATENT" for r in results) == 15,
        "feedback_count_29": len(list((RUN / "feedback").glob("B*.validation.json"))) == 29,
        "action_count_29": len(list((RUN / "actions").glob("B*.followup.json"))) == 29,
        "audit_event_count_29": audit.get("event_count") == 29,
        "formal_research_claim_false": audit.get("formal_research_claim") is False,
        "sealed_results_unchanged": not any(e.startswith("sealed result changed") for e in errors),
        "package_inputs_unchanged": not any("input changed" in e or "task changed" in e or "material hash" in e for e in errors),
    }
    if not all(checks.values()):
        errors.extend([f"failed check: {key}" for key, value in checks.items() if not value])

    verification = {
        "run_id": archive["run_id"],
        "verified_utc": utc_now(),
        "checks": checks,
        "errors": errors,
        "candidate_decision_counts": dict(Counter(r["decision"] for r in results)),
        "event_type_counts": dict(Counter(r["event_type"] for r in results)),
        "audit_status_counts": audit["status_counts"],
        "limitations": audit["global_gaps"],
        "formal_research_claim": False,
    }
    verification_path = RUN / "archive" / "final_verification.json"
    verification_path.write_text(json.dumps(verification, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    manifest_path = RUN / "archive" / "final_manifest.json"
    entries = []
    for path in sorted(p for p in RUN.rglob("*") if p.is_file() and p != manifest_path):
        entries.append({"path": path.relative_to(RUN).as_posix(), "sha256": sha256(path), "bytes": path.stat().st_size})
    manifest = {
        "run_id": archive["run_id"],
        "created_utc": utc_now(),
        "entry_count": len(entries),
        "pre_audit_manifest_sha256": sha256(RUN / "archive" / "pre_audit_manifest.json"),
        "verification_path": "archive/final_verification.json",
        "verification_sha256": sha256(verification_path),
        "entries": entries,
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "verified" if not errors else "verification_failed",
        "checks": checks,
        "errors": errors,
        "final_manifest": "archive/final_manifest.json",
        "final_manifest_sha256": sha256(manifest_path),
        "verification_sha256": sha256(verification_path),
    }, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
