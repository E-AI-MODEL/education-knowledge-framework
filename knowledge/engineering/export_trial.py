"""Read the indexed knowledge bank locally; optionally write a trial package."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
FRENCH_CASE = "knowledge/candidates/french-havo2-trial/case.json"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def unique_ids(rows, name):
    ids = {row["id"] for row in rows}
    if len(ids) != len(rows):
        raise ValueError(f"Dubbele ID in {name}")
    return ids


def load_package(root):
    catalog_path = root / "knowledge/index/catalog.json"
    registry_path = root / "knowledge/index/registry.json"
    catalog = read(catalog_path)
    registry = read(registry_path)
    unique_ids(registry["artifacts"], "bestandsregister")
    unique_ids(registry["sources"], "bronregister")
    artifacts = {a["id"]: a for a in registry["artifacts"]}
    sources = {s["id"]: s for s in registry["sources"]}
    cache = {}

    def resolve(entry):
        artifact = artifacts[entry["artifact_id"]]
        relative = artifact["publication_path"]
        if not relative:
            raise ValueError(f"Geen lokaal bestand voor {entry['id']}")
        path = (root / relative).resolve()
        if not path.is_relative_to(root.resolve()):
            raise ValueError(f"Pad buiten de repository: {entry['id']}")
        if path not in cache:
            raw = path.read_bytes()
            expected = artifact.get("publication_blob_sha")
            actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw, usedforsecurity=False).hexdigest()
            if actual != expected:
                raise ValueError(f"Bronbestand wijkt af van register: {relative}")
            cache[path] = json.loads(raw)
        value = cache[path]
        for segment in entry["pointer"].split("/")[1:]:
            segment = segment.replace("~1", "/").replace("~0", "~")
            value = value[int(segment)] if isinstance(value, list) else value[segment]
        if value["id"] != entry["id"]:
            raise ValueError(f"Index wijst naar ander record: {entry['id']}")
        return {"index": entry, "repository_path": relative, "data": value}

    groups = {
        "records": [x for x in catalog["records"] if x["kind"] == "candidate_record"],
        "relations": [x for x in catalog["relations"] if x["kind"] == "candidate_relation"],
        "curriculum": [x for x in catalog["records"] if x["kind"] == "curriculum_record"],
    }
    for name, entries in groups.items():
        if not entries:
            raise ValueError(f"Geen gegevens in {name}")
        unique_ids(entries, name)
    records = unique_ids(groups["records"], "kennisrecords")
    result = {name: [resolve(x) for x in entries] for name, entries in groups.items()}
    for row in result["records"]:
        if not all(key in row["data"] for key in ("provenance", "quality_status", "rights_status")):
            raise ValueError(f"Ontbrekende herkomst, beoordeling of rechten: {row['index']['id']}")
    for row in result["relations"]:
        rel = row["data"]
        endpoints = {rel["subject_id"], rel["object_id"]}
        if not endpoints <= records:
            raise ValueError(f"Relatie verwijst naar onbekend kennisrecord: {rel['id']}")
    case = root / FRENCH_CASE
    if str(case.relative_to(root)) in {a["publication_path"] for a in artifacts.values()}:
        # Application card is separate from knowledge records; the same index verifies its identity.
        entry = next(a for a in artifacts.values() if a["publication_path"] == FRENCH_CASE)
        raw = case.read_bytes()
        digest = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw, usedforsecurity=False).hexdigest()
        if digest != entry["publication_blob_sha"]:
            raise ValueError(f"Proefkaart wijkt af van register: {FRENCH_CASE}")
        data = json.loads(raw)
        if data["schema"] != "ekf-phase-trial/1" or not all(
            set(phase["knowledge_refs"]) <= records for phase in data["phases"]
        ):
            raise ValueError("Ongeldige proefkaart of kennisverwijzing")
        result["trial_cases"] = [{"repository_path": FRENCH_CASE, "data": data}]
    refs = {s for entries in groups.values() for x in entries for s in x.get("source_ids", [])}
    result["sources"] = [sources[s] for s in sorted(refs)]
    manifest = {
        "format": "ekf-trial/1",
        "catalog_sha256": hashlib.sha256(catalog_path.read_bytes()).hexdigest(),
        "counts": {name: len(rows) for name, rows in result.items()},
        "data_status": "original_record_status_preserved",
        "redistribution_clearance": "not_assessed",
    }
    return result, manifest


def write_package(root, output, data, manifest):
    if output.exists():
        raise ValueError("Kies een uitvoermap die nog niet bestaat.")
    with tempfile.TemporaryDirectory(prefix=".ekf-trial-", dir=output.parent) as tmp:
        package = Path(tmp) / "package"
        package.mkdir()
        for name, rows in data.items():
            with (package / f"{name}.jsonl").open("w", encoding="utf-8", newline="\n") as out:
                for row in rows:
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
        shutil.copytree(root / "knowledge/register", package / "register",
                        ignore=shutil.ignore_patterns("*.md"))
        shutil.copyfile(root / "LICENSE.md", package / "LICENSE.md")
        manifest["files_sha256"] = {
            str(p.relative_to(package)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(package.rglob("*")) if p.is_file()
        }
        (package / "manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        package.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="optionele nieuwe lokale uitvoermap")
    args = parser.parse_args()
    try:
        data, manifest = load_package(ROOT)
        if args.output:
            write_package(ROOT, args.output.resolve(), data, manifest)
        print(json.dumps(manifest, indent=2, ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
        print(f"Controle afgebroken: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
