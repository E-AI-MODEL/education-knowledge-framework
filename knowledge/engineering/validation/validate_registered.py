"""Run the existing candidate validator for every registered batch."""
import json
from pathlib import Path
import subprocess
import sys

REPO = Path(__file__).resolve().parents[3]
REGISTRY = REPO / "knowledge/index/registry.json"


def main():
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    artifacts = {a["id"]: a for a in registry["artifacts"]}
    for aid in registry["inputs"]["candidate_batch_artifact_ids"]:
        path = REPO / artifacts[aid]["publication_path"]
        batch = json.loads(path.read_text(encoding="utf-8"))
        args = [sys.executable, str(Path(__file__).with_name("validate.py")), str(path)]
        if "type_mapping" in batch["registry_versions"]:
            args.append("--extended")
        print(f"Validate {aid}: {batch['batch_id']}", flush=True)
        subprocess.run(args, check=True)


if __name__ == "__main__":
    main()
