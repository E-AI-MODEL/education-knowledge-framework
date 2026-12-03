"""Verify and optionally reconstruct the locked original source tree, offline.

The original snapshot contains only regular Git files (mode 100644).
Current definitions are not changed and historical workflows are not installed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def git_hash(kind, data):
    return hashlib.sha1(f"{kind} {len(data)}\0".encode("ascii") + data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parts(path):
    require(isinstance(path, str) and "\\" not in path, f"Unsafe path: {path!r}")
    segments = path.split("/")
    require(all(s and s not in (".", "..") and ":" not in s and "\0" not in s
                for s in segments), f"Unsafe path: {path!r}")
    return segments


def local_file(root, relative):
    p = root.joinpath(*parts(relative)).resolve()
    require(p.is_relative_to(root.resolve()) and p.is_file(),
            f"Missing or unsafe local file: {relative}")
    return p


def tree_hash(entries):
    """Git tree object hash from (original path, verified blob SHA) pairs."""
    root = {}
    for path, digest in entries:
        segments = parts(path)
        node = root
        for segment in segments[:-1]:
            node = node.setdefault(segment, {})
            require(isinstance(node, dict), f"Conflicting source path: {path}")
        require(segments[-1] not in node, f"Duplicate source path: {path}")
        node[segments[-1]] = digest

    def digest_tree(node):
        encoded = bytearray()
        for name, value in sorted(node.items(),
                                  key=lambda kv: (kv[0] + ("/" if isinstance(kv[1], dict) else "")).encode("utf-8")):
            directory = isinstance(value, dict)
            digest = digest_tree(value) if directory else value
            mode = "40000" if directory else "100644"
            encoded.extend(f"{mode} {name}\0".encode("utf-8"))
            encoded.extend(bytes.fromhex(digest))
        return git_hash("tree", bytes(encoded))

    return digest_tree(root)


def history_command(root, *args):
    """Read pinned local Git objects; never fetch or check out external code."""
    try:
        return subprocess.run(
            ["git", "-C", str(root), *args], check=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ValueError("Pinned original history unavailable; use a full Git clone") from exc


def historical_original(root, provenance, tree_cache):
    """Recover a redacted original from the pinned publication history."""
    revision = provenance["historical_original"]
    commit = revision["commit"]
    expected = provenance["blob_sha"]
    require(re.fullmatch(r"[a-f0-9]{40}", commit) is not None, "Invalid historical commit")
    if commit not in tree_cache:
        tree = history_command(root, "ls-tree", "-r", "-z", commit)
        rows = []
        for entry in tree.split(b"\0"):
            if not entry:
                continue
            metadata, name = entry.split(b"\t", 1)
            mode, kind, digest = metadata.decode("ascii").split()
            if mode == "100644" and kind == "blob":
                rows.append((name.decode("utf-8"), digest))
        tree_cache[commit] = rows
    path = provenance["path"]
    if revision.get("original_path_from_history"):
        prefix = revision["publication_prefix"]
        require(prefix == "technical-research/", "Unexpected historical prefix")
        candidates = [p for p, sha in tree_cache[commit]
                      if sha == expected and p.startswith(prefix)]
        require(len(candidates) == 1, "Historical original path missing or ambiguous")
        path = candidates[0][len(prefix):]
    else:
        candidates = [p for p, sha in tree_cache[commit]
                      if sha == expected and p == revision["publication_path"]]
        require(len(candidates) == 1, "Historical original path missing or ambiguous")
    parts(path)
    return path, history_command(root, "cat-file", "blob", expected)


def verify_snapshot(registry, root=ROOT):
    snapshot = registry["source_snapshot"]
    artifacts = registry["artifacts"]
    originals = [a for a in artifacts if a["origin"] == "source_snapshot"]
    require(len(originals) == snapshot["artifact_count"], "Source snapshot inventory count mismatch")
    ids = {a["id"] for a in artifacts}
    require(len(ids) == len(artifacts), "Duplicate artifact identity")
    copies = {}
    for a in artifacts:
        source_id = a["provenance"].get("source_snapshot_artifact_id")
        if source_id is not None and a["provenance"].get("role") == "exact_original_revision":
            copies.setdefault(source_id, []).append(a)
    output = {}
    revised = 0
    historical = 0
    tree_cache = {}
    hashes = []
    for a in originals:
        prov = a["provenance"]
        path, expected, size = prov["path"], prov["blob_sha"], prov["byte_size"]
        parts(path)
        require(a["availability"] in ("local_exact", "local_revised"),
                f"Original artifact not local: {a['id']}")
        current = local_file(root, a["publication_path"]).read_bytes()
        require(git_hash("blob", current) == a["publication_blob_sha"],
                f"Publication hash mismatch: {a['id']}")
        if a["availability"] == "local_exact":
            require(a["publication_blob_sha"] == expected, f"Wrong exact status: {a['id']}")
            data = current
        else:
            revised += 1
            require(a["publication_blob_sha"] != expected, f"Wrong revised status: {a['id']}")
            if "historical_original" in prov:
                path, data = historical_original(root, prov, tree_cache)
                historical += 1
            else:
                matches = [c for c in copies.get(a["id"], [])
                           if c["origin"] == "publication_native"
                           and c["availability"] == "local_exact"
                           and c["publication_blob_sha"] == expected
                           and c["provenance"]["blob_sha"] == expected
                           and c["provenance"].get("source_path") == path]
                require(len(matches) == 1, f"Exact original revision missing or ambiguous: {a['id']}")
                data = local_file(root, matches[0]["publication_path"]).read_bytes()
        require(path not in output, f"Duplicate source path: {path}")
        require(len(data) == size and git_hash("blob", data) == expected,
                f"Original byte size or blob mismatch: {a['id']} {path}")
        output[path] = data
        hashes.append((path, expected))
    actual_tree = tree_hash(hashes)
    require(actual_tree == snapshot["tree"], "Reconstructed source tree hash mismatch")
    return output, {
        "original_files": len(output),
        "unchanged_publications": len(output) - revised,
        "revised_publications_with_exact_original": revised,
        "originals_in_pinned_git_history": historical,
        "bytes": sum(map(len, output.values())),
        "source_commit": snapshot["commit"],
        "source_tree": actual_tree,
    }


def export_snapshot(registry, destination, root=ROOT):
    destination = Path(destination).resolve()
    require(not destination.is_relative_to(root.resolve()),
            "Export destination must be outside the active repository")
    require(not destination.exists(), "Export destination already exists")
    require(destination.parent.is_dir(), "Export parent directory does not exist")
    data, summary = verify_snapshot(registry, root)
    with tempfile.TemporaryDirectory(prefix=".source-snapshot-", dir=destination.parent) as temp:
        staging = Path(temp) / "snapshot"
        staging.mkdir()
        for path, content in data.items():
            target = staging.joinpath(*parts(path))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            target.chmod(0o644)
        require(not destination.exists(), "Export destination already exists")
        staging.rename(destination)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--output", type=Path)
    args = parser.parse_args()
    registry = json.loads((ROOT / "knowledge/index/registry.json").read_text(encoding="utf-8"))
    if args.check:
        _, summary = verify_snapshot(registry)
    else:
        summary = export_snapshot(registry, args.output)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
