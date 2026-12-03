"""Verify SHA-256 integrity of the replication package.

Checks:
  1. package/SHA256SUMS.txt  (input package files)
  2. package/materials/manifest.json  package_sha256 of each material
  3. run archive/final_manifest.json  (all sealed run records)
  4. run archive/pre_audit_manifest.json  (sealed candidate results)

Source materials (materials/M001-M016) and agent read outputs (reads/) are not
published; they are reported as WITHHELD and not counted as problems.

START_HERE.txt is expected to differ: one line holding a local path was redacted
before publication (see README). logs/tool_calls.jsonl received one archive entry
after the pre-audit seal; its sealed digest is checked against the line prefix.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PKG = ROOT / "package"
RUN = PKG / "outputs" / "run_20261113T020102Z"
EXPECTED_DIFF = {"START_HERE.txt"}
# Logs that were appended to after sealing: the sealed digest must match a line prefix.
APPEND_ONLY = {"logs/tool_calls.jsonl"}


def withheld(rel):
    rel = rel.replace("\\", "/")
    return (rel.startswith("materials/M") or rel.startswith("reads/")) and not rel.endswith("manifest.json")


def prefix_matches(path, digest):
    data = path.read_bytes()
    lines = data.splitlines(keepends=True)
    for n in range(len(lines), 0, -1):
        if hashlib.sha256(b"".join(lines[:n])).hexdigest() == digest:
            return n, len(lines)
    return None


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(label, base, pairs):
    ok = bad = expected = missing = held = 0
    for rel, digest in pairs:
        p = base / rel
        if not p.exists() and withheld(rel):
            held += 1
            continue
        if not p.exists():
            missing += 1
            print(f"  [MISSING] {label}: {rel}")
            continue
        if sha(p) == digest:
            ok += 1
        elif rel in APPEND_ONLY and prefix_matches(p, digest):
            n, total = prefix_matches(p, digest)
            expected += 1
            print(f"  [PREFIX-MATCH] {label}: {rel} (first {n} of {total} lines match sealed digest; later lines appended after sealing)")
        elif rel in EXPECTED_DIFF:
            expected += 1
            print(f"  [EXPECTED-DIFF] {label}: {rel} (redacted)")
        else:
            bad += 1
            print(f"  [MISMATCH] {label}: {rel}")
    print(f"{label}: ok={ok} mismatch={bad} missing={missing} expected_diff={expected} withheld={held}")
    return bad + missing


def main():
    problems = 0
    sums = []
    for line in (PKG / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split(None, 1)
            sums.append((rel.strip(), digest))
    problems += check("SHA256SUMS", PKG, sums)

    manifest = json.loads((PKG / "materials" / "manifest.json").read_text(encoding="utf-8"))
    problems += check("materials", PKG, [(m["path"], m["package_sha256"]) for m in manifest["materials"]])

    for name in ("final_manifest.json", "pre_audit_manifest.json"):
        data = json.loads((RUN / "archive" / name).read_text(encoding="utf-8"))
        problems += check(name, RUN, [(e["path"], e["sha256"]) for e in data["entries"]])

    print("RESULT:", "PASS" if problems == 0 else f"FAIL ({problems} problems)")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
