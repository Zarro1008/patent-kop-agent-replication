import argparse
import datetime as dt
import hashlib
import json
import pathlib
import uuid


ROOT = pathlib.Path(__file__).resolve().parents[3]
RUN_DIR = pathlib.Path(__file__).resolve().parents[1]


def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(value, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"
    path.write_bytes(data)


def collect_pages(value, key=""):
    pages = set()
    if isinstance(value, dict):
        for child_key, child in value.items():
            pages.update(collect_pages(child, str(child_key).lower()))
    elif isinstance(value, list):
        for child in value:
            pages.update(collect_pages(child, key))
    elif isinstance(value, int) and "page" in key:
        pages.add(value)
    return pages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--event", required=True)
    args = parser.parse_args()
    descriptor = next(item for item in load_json(ROOT / "cases.json")["event_order"] if item["event_id"] == args.event)
    task_path = ROOT / descriptor["task_file"]
    task = load_json(task_path)
    material_entry = next(item for item in load_json(ROOT / "materials" / "manifest.json")["materials"] if item["material_id"] == descriptor["material_id"])
    material_path = ROOT / material_entry["path"]
    if material_path.suffix.lower() == ".json":
        material_content = load_json(material_path)
        selected_pages = []
    else:
        from pypdf import PdfReader
        reader = PdfReader(str(material_path))
        selected_pages = sorted(collect_pages(task)) or list(range(1, len(reader.pages) + 1))
        material_content = {
            "page_count": len(reader.pages),
            "selected_pages": [
                {"page_number_1_based": page, "text": reader.pages[page - 1].extract_text()}
                for page in selected_pages if 1 <= page <= len(reader.pages)
            ],
        }
    returned = {
        "event_id": args.event,
        "descriptor": descriptor,
        "task": task,
        "task_sha256": sha256_file(task_path),
        "material_manifest_entry": material_entry,
        "material_content": material_content,
        "material_sha256": sha256_file(material_path),
        "selected_pdf_pages": selected_pages,
        "read_utc": utc_now(),
    }
    write_json(RUN_DIR / "reads" / f"{args.event}.json", returned)
    log_path = RUN_DIR / "logs" / "tool_calls.jsonl"
    records = [json.loads(line) for line in log_path.read_text(encoding="utf-8").splitlines()]
    entry = {
        "run_id": RUN_DIR.name,
        "event_id": args.event,
        "sequence": sum(record.get("event_id") == args.event for record in records) + 1,
        "utc_timestamp": utc_now(),
        "call_id": f"local-{uuid.uuid4()}",
        "platform_call_id": None,
        "parent_response_id": None,
        "tool_name": "local.read_event",
        "parameters": vars(args),
        "status": "ok",
        "full_return": returned,
        "return_sha256": hashlib.sha256(json.dumps(returned, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
    }
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(returned, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
