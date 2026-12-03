import argparse
import datetime as dt
import hashlib
import json
import pathlib
import uuid

from pypdf import PdfReader


ROOT = pathlib.Path(__file__).resolve().parents[3]
RUN_DIR = pathlib.Path(__file__).resolve().parents[1]


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--event", required=True)
    args = parser.parse_args()
    task_path = ROOT / "cases" / f"{args.event}.json"
    task = json.loads(task_path.read_text(encoding="utf-8"))
    material_path = ROOT / "materials" / "M011.pdf"
    reader = PdfReader(str(material_path))
    indices = sorted({item["pdf_page_index_zero_based"] for item in task["primary_passages"]})
    call_id = f"local-{uuid.uuid4()}"
    returned = {
        "event_id": args.event,
        "call_id": call_id,
        "material_id": "M011",
        "material_sha256": digest(material_path),
        "pages": [
            {"pdf_page_index_zero_based": index, "pdf_page_number_1_based": index + 1, "text": reader.pages[index].extract_text()}
            for index in indices
        ],
        "read_utc": now(),
    }
    output = RUN_DIR / "reads" / f"{args.event}.pdf_pages.json"
    output.write_text(json.dumps(returned, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    log_path = RUN_DIR / "logs" / "tool_calls.jsonl"
    records = [json.loads(line) for line in log_path.read_text(encoding="utf-8").splitlines()]
    entry = {
        "run_id": RUN_DIR.name,
        "event_id": args.event,
        "sequence": sum(record.get("event_id") == args.event for record in records) + 1,
        "utc_timestamp": now(),
        "call_id": call_id,
        "platform_call_id": None,
        "parent_response_id": None,
        "tool_name": "local.read_flow_pdf",
        "parameters": {"event": args.event, "indices": indices},
        "status": "ok",
        "full_return": returned,
        "return_sha256": hashlib.sha256(json.dumps(returned, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
    }
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(returned, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
