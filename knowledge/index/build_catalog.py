"""Build the combined catalogue from its registered inputs, without network access.

The catalogue is a derived view. It is not a second authority for definitions,
source editions, candidate semantics or admission decisions.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "knowledge/index"


# Source-specific readings of historical context rules. These target only the
# comparable teaching activity. Implementation settings remain in the source.
CONTEXT_VARIANT_TARGETS = {
    "/srl_model/states/0": "MS-000041",
    "/srl_model/states/1": "MS-000045",
    "/srl_model/states/2": "MS-000053",
    "/srl_model/states/3": "MS-000051",
    "/interaction_protocol/logic_gates/0": "MS-000029",
    "/interaction_protocol/logic_gates/1": "WF-000099",
    "/interaction_protocol/logic_gates/2": "MS-000054",
    "/interaction_protocol/logic_gates/3": "WF-000070",
    "/interaction_protocol/logic_gates/4": "SK-000099",
    "/interaction_protocol/logic_gates/5": "HOB-000083",
    "/interaction_protocol/logic_gates/6": "MP-000002",
}
VERSIONED_RUBRIC_SOURCES = {"SRC-000008", "SRC-000009"}
MODEL_REVIEW_SELECTORS = {
    "SRC-000053": r"/(?:hard_constraints|soft_constraints|synergies|legacy_relation_model_reference/edges|declared_relation_catalog)/[0-9]+",
    "SRC-000055": r"/delivery_guardrails/rules/[0-9]+",
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(rows, key, label):
    result = {}
    for row in rows:
        k = row[key]
        require(isinstance(k, str) and k and k not in result, f"{label}: duplicate or invalid ID {k!r}")
        result[k] = row
    return result


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def safe_path(root, relative):
    require(isinstance(relative, str) and relative and not Path(relative).is_absolute(), f"Invalid relative path: {relative}")
    p = (root / relative).resolve()
    require(p.is_relative_to(root.resolve()) and p.is_file(), f"Missing or unsafe local artifact: {relative}")
    return p


def pointer(value, selector):
    if selector == "":
        return value
    require(isinstance(selector, str) and selector.startswith("/"), f"Invalid JSON pointer: {selector}")
    for raw in selector[1:].split("/"):
        require(re.search(r"~(?![01])", raw) is None, f"Invalid JSON pointer escape: {selector}")
        key = raw.replace("~1", "/").replace("~0", "~")
        try:
            if isinstance(value, list):
                require(re.fullmatch(r"0|[1-9][0-9]*", key) is not None, f"Invalid array pointer: {selector}")
                value = value[int(key)]
            else:
                value = value[key]
        except (IndexError, KeyError, TypeError) as exc:
            raise ValueError(f"Unresolved JSON pointer: {selector}") from exc
    return value


def check_registered_payloads(root, registered):
    """Reject new files in managed payload directories unless registered."""
    managed = ("knowledge/candidates", "knowledge/curriculum", "knowledge/engineering/curriculum", "knowledge/sources", "technical-research")
    for folder in managed:
        directory = root / folder
        if directory.is_dir():
            for path in directory.rglob("*"):
                if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
                    continue
                require(path.resolve() in registered, f"Unregistered payload file: {path.relative_to(root)}")


def normalize_index(decisions, known, read_artifact, arts, sources, declared_batches):
    """Validate version-bound identity decisions, without merging records."""
    require(decisions["schema_version"] == "1.0", "Unsupported identity decision schema")
    require(decisions["status"] == "author_comparison_not_independently_reviewed",
            "Unexpected identity review status")
    require(type(decisions["revision"]) is int and decisions["revision"] > 0,
            "Invalid identity decision revision")
    require(isinstance(decisions["method"], str) and decisions["method"].strip(),
            "Missing comparison method")
    versions = unique(decisions["batch_versions"], "artifact_id", "normalization batches")
    require(set(versions) == declared_batches, "Normalization batch coverage mismatch")
    for aid, version in versions.items():
        require(version["blob_sha"] == arts[aid]["publication_blob_sha"],
                f"Stale normalization batch: {aid}")
    candidates = {rid: r for rid, r in known.items() if r["kind"] == "candidate_record"}
    comparisons = unique(decisions["comparisons"], "id", "comparison groups")
    memberships = {}
    valid_dispositions = {"shared_source_identity", "scoped_shared_meaning",
                          "preserve_variants", "separate_roles", "distinct_content"}
    for cid, c in comparisons.items():
        require(re.fullmatch(r"CMP-[0-9]{6}", cid) is not None, f"Invalid comparison ID: {cid}")
        require(c["disposition"] in valid_dispositions, f"Unknown comparison disposition: {cid}")
        require(c["review_depth"] == "record_definition_and_type_comparison",
                f"Unsupported comparison depth: {cid}")
        require(all(isinstance(c[k], str) and c[k].strip() for k in ("label", "basis")),
                f"Missing comparison rationale: {cid}")
        require(isinstance(c["record_ids"], list) and c["record_ids"],
                f"Empty comparison group: {cid}")
        for rid in c["record_ids"]:
            require(rid in candidates, f"Unknown comparison member: {rid}")
            require(rid not in memberships, f"Duplicate comparison membership: {rid}")
            memberships[rid] = {"comparison_id": cid, "identity_id": None}
    require(set(memberships) == set(candidates), "Normalization record coverage mismatch")

    identities = unique(decisions["identities"], "id", "shared identities")
    anchors = {}
    identity_comparisons = set()
    for nid, identity in identities.items():
        require(re.fullmatch(r"NID-[0-9]{6}", nid) is not None, f"Invalid identity ID: {nid}")
        require(identity["record_merge"] is False and identity["production_admitted"] is False,
                f"Unauthorized record merge or admission: {nid}")
        require(all(isinstance(identity[k], str) and identity[k].strip()
                    for k in ("label", "meaning_scope")), f"Missing identity scope: {nid}")
        cid = identity["comparison_id"]
        require(cid in comparisons, f"Unknown identity comparison: {nid}")
        ids = identity["record_ids"]
        require(isinstance(ids, list) and len(ids) >= 2 and len(ids) == len(set(ids)),
                f"Invalid identity members: {nid}")
        require(set(ids) <= set(comparisons[cid]["record_ids"]),
                f"Identity crosses its comparison group: {nid}")
        members = [candidates[rid] for rid in ids]
        require(all(r["type_id"] == identity["type_id"] for r in members),
                f"Identity type mismatch: {nid}")
        raw_members = [pointer(read_artifact(r["artifact_id"]), r["pointer"]) for r in members]
        require(len({r["profile_id"] for r in raw_members}) == 1,
                f"Identity profile mismatch: {nid}")
        anchor = identity["canonical_curriculum_id"]
        if identity["kind"] == "curriculum_source_identity":
            require(comparisons[cid]["disposition"] == "shared_source_identity"
                    and identity["status"] == "source_identity_matched",
                    f"Wrong source identity status: {nid}")
            require(anchor in known and known[anchor]["kind"] == "curriculum_record",
                    f"Unknown curriculum identity: {nid}")
            require(anchor not in anchors, f"Duplicate curriculum identity: {anchor}")
            source = known[anchor]
            raw_source = pointer(read_artifact(source["artifact_id"]), source["pointer"])
            for member, raw in zip(members, raw_members):
                # The candidate cites the exact normalized curriculum dataset;
                # the curriculum row retains the upstream statutory source.
                derived = [sources[sid] for sid in member["source_ids"]]
                require(len(derived) == 1
                        and derived[0]["kind"] == "derived_dataset"
                        and derived[0]["snapshot_artifact_id"] == source["artifact_id"]
                        and derived[0]["source_version"] == source["edition"]
                        and derived[0]["provenance"]["blob_sha"] == arts[source["artifact_id"]]["publication_blob_sha"]
                        and member["type_id"] == source["type_id"]
                        and raw["content"]["source_goal_ref"] == anchor
                        and raw["content"]["original_statement"] == raw_source["original_statement"]
                        and len(raw["provenance"]["source_refs"]) == 1
                        and raw["provenance"]["source_refs"][0]["selector"] == source["pointer"],
                        f"Curriculum identity evidence mismatch: {nid} {member['id']}")
                if "source_edition" in raw["content"]:
                    require(raw["content"]["source_edition"] == source["edition"],
                            f"Curriculum identity edition mismatch: {nid}")
            anchors[anchor] = nid
        elif identity["kind"] == "scoped_shared_meaning":
            require(comparisons[cid]["disposition"] == "scoped_shared_meaning"
                    and identity["status"] == "author_scope_comparison" and anchor is None,
                    f"Wrong scoped identity status: {nid}")
            require(not identity["type_id"].startswith("F01."),
                    f"Curriculum goal requires source identity: {nid}")
        else:
            raise ValueError(f"Unknown identity kind: {nid}")
        for rid in ids:
            require(memberships[rid]["identity_id"] is None,
                    f"Duplicate shared identity membership: {rid}")
            memberships[rid]["identity_id"] = nid
        identity_comparisons.add(cid)
    require(identity_comparisons == {cid for cid, c in comparisons.items()
             if c["disposition"] in ("shared_source_identity", "scoped_shared_meaning")},
            "Missing or unexpected identity decision")
    return memberships, anchors



def historical_skill_entry(text, selector):
    """Read an exact simple YAML list entry without adding a parser dependency.

    Restricted to the three pinned skills registries: scalar fields and inline
    lists are preserved verbatim. This is not a general YAML parser.
    """
    lines = text.splitlines()
    require(re.fullmatch(r"L[1-9][0-9]*", selector) is not None,
            f"Invalid skill line selector: {selector}")
    n = int(selector[1:]) - 1
    require(n < len(lines), f"Unresolved skill line: {selector}")
    match = re.fullmatch(r"  - id: ((?:LSF|TSF|LSK|TSK|AIS)-[A-Z0-9]+)", lines[n])
    require(match is not None, f"Skill selector does not identify a source entry: {selector}")
    entry = {"id": match.group(1)}
    for line in lines[n+1:]:
        if line.startswith("  - id:") or (line and not line[0].isspace()):
            break
        field = re.fullmatch(r"    (label|description|family|applies_to|observable_examples): (.+)", line)
        if field:
            require(field.group(1) not in entry, f"Repeated skill source field: {selector}")
            entry[field.group(1)] = field.group(2)
    require({"label", "description"} <= set(entry), f"Incomplete skill source: {selector}")
    if not entry["id"].startswith(("LSF-", "TSF-")):
        require("observable_examples" in entry, f"Missing skill source examples: {selector}")
    return entry

LEGACY_PILOT_SELECTORS = {
    "SRC-000002": (("command_library", "command_profiles"), r"(/[a-z_]+)", ()),
    "SRC-000003": (("flag_model", "meta_flag_definitions"), r"([A-Z][A-Z0-9_]*)", ()),
    "SRC-000004": (("legacy_band_fix_defaults",),
                   r"\[legacy_rubric_id=([A-Za-z0-9_]+),legacy_band_id=([A-Za-z0-9_]+)\]",
                   ("legacy_rubric_id", "legacy_band_id")),
    "SRC-000005": (("workforms",), r"\[id=([A-Za-z0-9_-]+)\]", ("id",)),
    "SRC-000010": (("workforms",), r"\[slug=([A-Za-z0-9_-]+)\]", ("slug",)),
}


def verify_legacy_pilot_selector(document, source_id, selector):
    """Check the original pilot selector against its registered local source."""
    path, suffix, fields = LEGACY_PILOT_SELECTORS[source_id]
    pattern = re.escape(".".join(path)) + (suffix if fields else r"\." + suffix)
    match = re.fullmatch(pattern, selector)
    require(match is not None, f"Unsupported legacy pilot selector: {source_id} {selector}")

    value = document
    for part in path:
        require(isinstance(value, dict) and part in value,
                f"Unresolved legacy pilot selector: {source_id} {selector}")
        value = value[part]

    if not fields:
        key = match.group(1)
        require(isinstance(value, dict) and key in value and isinstance(value[key], dict),
                f"Unresolved legacy pilot selector: {source_id} {selector}")
        return
    require(isinstance(value, list), f"Unresolved legacy pilot selector: {source_id} {selector}")
    criteria = dict(zip(fields, match.groups()))
    matches = [row for row in value if isinstance(row, dict)
               and all(row.get(field) == expected for field, expected in criteria.items())]
    require(matches, f"Unresolved legacy pilot selector: {source_id} {selector}")
    require(len(matches) == 1, f"Ambiguous legacy pilot selector: {source_id} {selector}")


MICROSTRUCTURE_SOURCES = {"SRC-000079": "ARG", "SRC-000080": "LRI",
                          "SRC-000081": "LSR", "SRC-000082": "TDJ",
                          "SRC-000083": "TPJ", "SRC-000084": "TSF"}

def historical_microstructure_entry(text, selector, sid):
    """Read an exact registered group or operation block from a pinned YAML source."""
    require(sid in MICROSTRUCTURE_SOURCES and re.fullmatch(r"L[1-9][0-9]*", selector),
            f"Invalid microstructure selector: {selector}")
    lines = text.splitlines()
    n = int(selector[1:]) - 1
    require(n < len(lines), f"Unresolved microstructure line: {selector}")
    prefix = MICROSTRUCTURE_SOURCES[sid]
    match = re.fullmatch(r"  - id: ((?:MS-" + prefix + r"-[0-9]+|" + prefix + r"-G[0-9]+))", lines[n])
    require(match is not None, f"Microstructure selector does not identify a source entry: {selector}")
    end = n + 1
    while end < len(lines) and not lines[end].startswith("  - id:") and not (lines[end] and not lines[end][0].isspace()):
        end += 1
    raw = "\n".join(lines[n:end]).rstrip()
    label = re.search(r"^    label: (.+)$", raw, re.MULTILINE)
    group = re.search(r"^    group: (.+)$", raw, re.MULTILINE)
    require(label is not None, f"Missing microstructure label: {selector}")
    if match.group(1).startswith("MS-"):
        require(group is not None and re.fullmatch(prefix + r"-G[0-9]+", group.group(1))
                and "    description: " in raw and "    observable_signal: " in raw,
                f"Incomplete microstructure entry: {selector}")
    else:
        require(group is None, f"Invalid microstructure group: {selector}")
    return {"id": match.group(1), "label": label.group(1),
            "group": group.group(1) if group else None, "raw_text": raw}


# Author-reviewed, version-bound routes to already registered implementations.
# These are related variants, not assertions of semantic identity.
REMEDIATION_VARIANT_TARGETS = {
    "REM-01": ("FIX-000007", "F10.P03.C05"),
    "REM-02": ("WF-000057", "F07.P03.C04"),
    "REM-04": ("WF-000060", "F07.P03.C04"),
    "REM-05": ("WF-000058", "F07.P03.C04"),
    "REM-06": ("WF-000059", "F07.P03.C04"),
    "REM-07": ("WF-000062", "F07.P03.C04"),
    "REM-08": ("WF-000063", "F07.P03.C04"),
    "REM-09": ("WF-000092", "F07.P03.C04"),
    "REM-11": ("WF-000068", "F07.P03.C04"),
}
REMEDIATION_NEW_TARGETS = {
    "REM-03": ("HRP-000001", "F10.P03.C01"),
    "REM-10": ("HRP-000002", "F10.P02.C01"),
}

def historical_remediation_entry(text, selector):
    """Read an exact intervention entry from the pinned remediation registry."""
    require(re.fullmatch(r"L[1-9][0-9]*", selector), f"Invalid remediation selector: {selector}")
    lines = text.splitlines()
    n = int(selector[1:]) - 1
    require(n < len(lines), f"Unresolved remediation line: {selector}")
    match = re.fullmatch(r"  - id: (REM-[0-9]{2})", lines[n])
    require(match is not None, f"Remediation selector does not identify a source entry: {selector}")
    end = n + 1
    while end < len(lines) and not lines[end].startswith("  - id:") and not (lines[end] and not lines[end][0].isspace()):
        end += 1
    raw = "\n".join(lines[n:end]).rstrip()
    label = re.search(r"^    label: (.+)$", raw, re.MULTILINE)
    require(label is not None and "    purpose: " in raw and "    pattern:" in raw,
            f"Incomplete remediation entry: {selector}")
    return {"id": match.group(1), "label": label.group(1), "raw_text": raw}


def build_cross_batch_relations(reg, arts, known, predicates, relations, read_artifact):
    """Index explicit, version-bound edges without rewriting either record batch."""
    aid = reg["inputs"].get("cross_batch_relation_artifact_id")
    if aid is None:
        return []
    require(aid in arts and arts[aid]["publication_path"] == "knowledge/index/cross-batch-relations.json",
            "Invalid cross-batch relation input")
    doc = read_artifact(aid)
    require(doc["schema_version"] == "1.0" and doc["status"] == "candidate_not_independently_reviewed",
            "Invalid cross-batch relation status")
    rows = unique(doc["relations"], "id", "cross-batch relations")
    used = {(e["subject_id"], e["predicate"], e["object_id"]) for e in relations}
    output = []
    for n, (rid, edge) in enumerate(rows.items()):
        s, o, predicate = edge["subject_id"], edge["object_id"], edge["predicate"]
        require(s != o and s in known and o in known
                and all(known[x]["kind"] == "candidate_record" for x in (s, o)),
                f"Unresolved cross-batch endpoint: {rid}")
        require(known[s]["artifact_id"] != known[o]["artifact_id"],
                f"Cross-batch relation has local endpoints: {rid}")
        require(predicate in predicates and (s, predicate, o) not in used,
                f"Invalid or duplicate cross-batch predicate: {rid}")
        used.add((s, predicate, o))
        for key, endpoint in (("subject_version", s), ("object_version", o)):
            expected = known[endpoint]["artifact_id"]
            require(edge[key] == {"artifact_id": expected, "blob_sha": arts[expected]["publication_blob_sha"]},
                    f"Stale cross-batch endpoint: {rid}")
        require(edge["production_admitted"] is False and edge["review_status"] == "not_checked",
                f"Unauthorized cross-batch admission: {rid}")
        for key in ("rationale", "conditions", "context"):
            require(isinstance(edge[key], str) and edge[key].strip(), f"Missing cross-batch {key}: {rid}")
        require(edge["provenance"]["origin"] == "derived"
                and isinstance(edge["provenance"]["basis"], str)
                and edge["provenance"]["basis"].strip(), f"Missing cross-batch provenance: {rid}")
        for endpoint in (s, o):
            known[endpoint].setdefault("cross_batch_relation_ids", []).append(rid)
        output.append(dict(id=rid, kind="candidate_relation", artifact_id=aid,
                           pointer=f"/relations/{n}", subject_id=s, object_id=o, predicate=predicate,
                           source_relation_type=None, status=edge["review_status"], production_admitted=False))
    return output


def historical_yaml_record(text, selector):
    """Preserve the exact anchored YAML record block, not a fuzzy term match.

    These versioned registries use two-space list entries and four-space
    record fields. Stop at the next sibling or top-level section.
    """
    require(re.fullmatch(r"L[1-9][0-9]*", selector) is not None,
            f"Invalid historical YAML selector: {selector}")
    lines = text.splitlines()
    start = int(selector[1:]) - 1
    require(0 <= start < len(lines), f"Invalid historical YAML line: {selector}")
    match = re.fullmatch(r"  - id: ([A-Za-z0-9_-]+)\s*", lines[start])
    require(match is not None, f"Historical YAML selector is not a record: {selector}")
    end = start + 1
    while end < len(lines) and (not lines[end].strip() or re.match(r"\s{3,}", lines[end])):
        end += 1
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    return dict(id=match.group(1), start_line=start + 1, end_line=end,
                text="\n".join(lines[start:end]))


def build_source_routes(reg, arts, sources, locators, known, aliases, read_artifact, read_text_artifact=None):
    """Validate scoped source derivations without promoting archived source rows."""
    result = []
    used = set()
    registered_routes = {}
    declared = reg["inputs"].get("source_route_artifact_ids", [])
    require(len(declared) == len(set(declared)), "Duplicate source-route input")
    actual = {aid for aid, artifact in arts.items()
              if (artifact["publication_path"] or "").startswith("knowledge/candidates/")
              and artifact["publication_path"].endswith("/source-routes.json")}
    require(set(declared) == actual, "Undeclared or missing source-route input")
    for aid in declared:
        doc = read_artifact(aid)
        require(doc["schema_version"] == "1.0", "Unsupported source-route schema")
        sid = doc["source_id"]
        require(sid in sources, f"Unknown route source: {sid}")
        source = sources[sid]
        snap = source["snapshot_artifact_id"]
        require(snap == doc["source_artifact_id"] and source["availability"] == "local"
                and doc["source_blob_sha"] == source["provenance"]["blob_sha"]
                and arts[snap]["publication_blob_sha"] == doc["source_blob_sha"],
                f"Stale source-route snapshot: {sid}")
        versions = unique(doc["target_batch_versions"], "artifact_id", "route target batches")
        require(set(versions) <= set(reg["inputs"]["candidate_batch_artifact_ids"]),
                "Undeclared route target batch")
        for bid, version in versions.items():
            require(version["blob_sha"] == arts[bid]["publication_blob_sha"],
                    f"Stale route target batch: {bid}")
        rows = unique(doc["routes"], "locator_id", "source routes")
        versioned_rubrics = sid in VERSIONED_RUBRIC_SOURCES
        expected = {lid for lid, row in locators.items() if row["source_id"] == sid}
        require(set(rows) == expected, f"Incomplete source-route coverage: {sid}")
        skill_source = sid in {"SRC-000086", "SRC-000087", "SRC-000088"}
        micro_source = sid in MICROSTRUCTURE_SOURCES
        remediation_source = sid == "SRC-000085"
        dictionary_source = sid in {"SRC-000067", "SRC-000068"}
        if skill_source or micro_source or remediation_source or dictionary_source:
            require(read_text_artifact is not None, f"Missing text reader: {sid}")
            raw_source = read_text_artifact(snap)
        else:
            raw_source = read_artifact(snap)
        for index, route in enumerate(doc["routes"]):
            lid, rid = route["locator_id"], route["target_record_id"]
            loc = locators[lid]
            require(lid not in used, f"Repeated source route: {lid}")
            used.add(lid)
            require(route["source_id"] == sid and route["selector"] == loc["selector"]
                    and route["source_blob_sha"] == doc["source_blob_sha"]
                    and route["production_admitted"] is False
                    and isinstance(route["basis"], str) and route["basis"].strip(),
                    f"Source-route provenance or status mismatch: {lid}")
            require(rid in known and known[rid]["kind"] == "candidate_record",
                    f"Unknown route target: {lid}")
            member = known[rid]
            kind = route["disposition"]
            # The source classification belongs to the locator, not its target.
            # Each source kind has explicit allowed target types and dispositions.
            source_kind = loc.get("source_kind")
            target_type = member["type_id"]
            compatible = False
            human_action_source = (sid in {"SRC-000070", "SRC-000071", "SRC-000072", "SRC-000073"}
                                   and source_kind is None and loc["family_ids"] == ["F03"]
                                   and re.fullmatch(r"/entries/[0-9]+", loc["selector"]) is not None)
            skill_entry = historical_skill_entry(raw_source, loc["selector"]) if skill_source else None
            micro_entry = historical_microstructure_entry(raw_source, loc["selector"], sid) if micro_source else None
            remediation_entry = historical_remediation_entry(raw_source, loc["selector"]) if remediation_source else None
            dictionary_entry = historical_yaml_record(raw_source, loc["selector"]) if dictionary_source else None
            if dictionary_source:
                compatible = (source_kind is None and loc["family_ids"] == ["F14"]
                              and loc["taxonomy_parent_ids"] == ["F14.P01"]
                              and route.get("source_entry") == dictionary_entry
                              and target_type == "F14.P01.C01"
                              and (kind == "new_candidate_derivation"
                                   or (sid == "SRC-000067" and kind == "historical_dictionary_scope_route")))
            elif remediation_source:
                targets = (REMEDIATION_NEW_TARGETS if kind == "new_candidate_derivation"
                           else REMEDIATION_VARIANT_TARGETS if kind == "related_existing_variant" else {})
                compatible = (source_kind is None and loc["family_ids"] == ["F10"]
                              and loc["taxonomy_parent_ids"] == ["F10.P02"]
                              and route.get("source_entry") == remediation_entry
                              and targets.get(remediation_entry["id"]) == (rid, target_type))
            elif sid == "SRC-000007" and source_kind == "microdescriptor":
                entry = pointer(raw_source, loc["selector"])
                compatible = (loc["family_ids"] == ["F09"] and loc["taxonomy_parent_ids"] == ["F09.P04"]
                              and route.get("source_entry") == entry
                              and entry.get("role") == "band_evidence_descriptor"
                              and entry.get("may_directly_set_band") is False
                              and target_type == "F09.P04.C03"
                              and kind == "new_candidate_derivation")
            elif micro_source:
                compatible = (source_kind is None and loc["family_ids"] == ["F03"]
                              and loc["taxonomy_parent_ids"] == ["F03.P07"]
                              and route.get("source_entry") == micro_entry
                              and kind == "new_candidate_derivation"
                              and ((micro_entry["group"] is None and target_type == "F14.P02.C02")
                                   or (micro_entry["group"] is not None and target_type in {"F03.P07.C01", "F03.P07.C02"})))
            elif skill_source:
                is_family = skill_entry["id"].startswith(("LSF-", "TSF-"))
                correct_registry = (sid == "SRC-000087" and skill_entry["id"].startswith(("LSF-", "LSK-"))
                                    or sid == "SRC-000088" and skill_entry["id"].startswith(("TSF-", "TSK-"))
                                    or sid == "SRC-000086" and skill_entry["id"].startswith("AIS-"))
                compatible = (correct_registry and source_kind is None and "F03" in loc["family_ids"]
                              and route.get("source_entry") == skill_entry
                              and ((is_family and target_type == "F14.P02.C02"
                                    and kind == "new_candidate_derivation")
                                   or (not is_family
                                       and re.fullmatch(r"F03\.P0[1-6]\.C0[1-7]", target_type or "") is not None
                                       and kind in {"new_candidate_derivation", "related_existing_variant"})))
            elif sid == "SRC-000008" and source_kind in {"fix", "flag"}:
                prior = registered_routes.get(route.get("prior_locator_id"))
                compatible = (prior is not None and prior["target_record_id"] == rid
                              and ((source_kind == "fix" and loc["taxonomy_parent_ids"] == ["F10.P03"]
                                    and kind == "historical_exact_fix_route" and prior["source_id"] == "SRC-000004")
                                   or (source_kind == "flag" and loc["taxonomy_parent_ids"] == ["F09.P05"]
                                       and kind == "historical_exact_flag_route" and prior["source_id"] == "SRC-000003")))
            elif versioned_rubrics and source_kind == "command":
                # Code equality is not meaning equality across releases.
                key = loc["selector"].rsplit("/", 1)[-1]
                separate = {
                    "SRC-000008": {"~1beeld": "HIV-000001", "~1quizgen": "HIV-000003",
                                   "~1tool_aware": "HIV-000005", "~1collectief": "HIV-000009"},
                    "SRC-000009": {"~1beeld": "HIV-000001", "~1quizgen": "HIV-000002",
                                   "~1diff": "HIV-000004", "~1tool_aware": "HIV-000005",
                                   "~1verify": "HIV-000006", "~1triangulatie": "HIV-000007",
                                   "~1chain": "HIV-000008", "~1collectief": "HIV-000009"},
                }[sid].get(key)
                alternate = {"~1falsificatie": "~1twist", "~1mens_vs_ai": "~1auteurschap"} if sid == "SRC-000009" else {}
                prior = registered_routes.get(route.get("prior_locator_id"))
                entry = pointer(raw_source, loc["selector"])
                compatible = (loc["taxonomy_parent_ids"] == ["F10.P04"]
                              and isinstance(entry, str) and route.get("source_entry") == entry
                              and ((separate is not None and kind == "new_candidate_derivation"
                                    and rid == separate and target_type == "F07.P03.C04")
                                   or (separate is None and kind == "historical_versioned_command_route"
                                       and prior is not None and prior["source_id"] == "SRC-000002"
                                       and prior["selector"] == "/command_library/command_profiles/" + alternate.get(key, key)
                                       and prior["target_record_id"] == rid)))
            elif sid == "SRC-000009" and source_kind == "fix":
                compatible = (loc["taxonomy_parent_ids"] == ["F10.P03"]
                              and kind == "historical_versioned_fix_route"
                              and (target_type == "F07.P03.C04" or target_type.startswith("F10.")))
            elif versioned_rubrics:
                expected_route = ("new_candidate_derivation" if source_kind == "rubric"
                                  else "historical_band_definition_route")
                compatible = (loc["taxonomy_parent_ids"] == ["F14.P02"]
                              and route.get("source_entry") == pointer(raw_source, loc["selector"])
                              and kind == expected_route and target_type == "F14.P02.C02")
            elif sid == "SRC-000001" and source_kind in {"rubric", "rubric_band"}:
                entry = pointer(raw_source, loc["selector"])
                compatible = (route.get("source_entry") == entry and loc["family_ids"] == ["F14"]
                              and ((source_kind == "rubric" and kind == "new_candidate_derivation"
                                    and target_type == "F14.P02.C02")
                                   or (source_kind == "rubric_band" and kind == "historical_band_observation_route"
                                       and target_type == "F09.P04.C03")))
            elif sid == "SRC-000054":
                compatible = (route.get("source_entry") == pointer(raw_source, loc["selector"])
                              and kind == "historical_didactic_variant_route"
                              and CONTEXT_VARIANT_TARGETS.get(loc["selector"]) == rid)
            elif sid == "SRC-000059":
                entry = pointer(raw_source, loc["selector"])
                selector = loc["selector"]
                if re.fullmatch(r"/rubrics/[0-9]+", selector):
                    compatible = (route.get("source_entry") == entry and kind == "new_candidate_derivation"
                                  and target_type == "F14.P02.C02")
                elif re.fullmatch(r"/rubrics/[0-9]+/bands/[0-9]+", selector):
                    compatible = (route.get("source_entry") == entry and kind == "historical_band_definition_route"
                                  and target_type == "F14.P02.C02")
                else:
                    targets = {
                        "/interaction_protocol/logic_gates/0": "MS-000029",
                        "/interaction_protocol/logic_gates/1": "WF-000099",
                        "/interaction_protocol/logic_gates/2": "MS-000054",
                        "/srl_model/states/0": "MS-000041",
                        "/srl_model/states/1": "MS-000045",
                        "/srl_model/states/2": "MS-000053",
                        "/srl_model/states/3": "MS-000051",
                    }
                    compatible = (route.get("source_entry") == entry and kind == "historical_didactic_variant_route"
                                  and targets.get(selector) == rid)
            elif sid == "SRC-000052":
                entry = pointer(raw_source, loc["selector"])
                compatible = (route.get("source_entry") == entry
                              and re.fullmatch(r"/rubric_registry/[0-9]+", loc["selector"]) is not None
                              and kind == "historical_registry_route" and target_type == "F14.P02.C02")
            elif source_kind == "workform":
                compatible = ("F07" in loc["family_ids"] and target_type == "F07.P03.C04"
                              and kind in {"new_candidate_derivation", "existing_source_derivation",
                                           "related_existing_variant"})
            elif source_kind == "prompt_category":
                compatible = ("F10" in loc["family_ids"] and target_type == "F07.P03.C04"
                              and kind == "historical_category_route")
            elif source_kind == "flag":
                compatible = ("F09" in loc["family_ids"]
                              and "F09.P05" in loc["taxonomy_parent_ids"]
                              and target_type in {"F09.P05.C01", "F09.P05.C02",
                                                  "F09.P05.C03", "F09.P05.C04"}
                              and kind in {"new_candidate_derivation", "existing_source_derivation"})
            elif source_kind == "intervention_mode":
                compatible = ("F10" in loc["family_ids"]
                              and "F10.P02" in loc["taxonomy_parent_ids"]
                              and ((kind == "new_candidate_derivation"
                                    and (target_type in {f"F10.P02.C0{n}" for n in range(1, 7)}
                                         or (route["selector"] == "/intervention_model/mode_definitions/scaffold"
                                             and target_type == "F10.P05.C03")))
                                   or (kind == "related_existing_variant"
                                       and route["selector"] == "/intervention_model/mode_definitions/fade"
                                       and target_type == "F10.P06.C01")))
            elif source_kind == "command":
                instruction_types = {f"F10.P04.C0{n}" for n in range(1, 8)}
                compatible = ("F10" in loc["family_ids"] and "F10.P04" in loc["taxonomy_parent_ids"]
                              and ((kind == "new_candidate_derivation"
                                    and target_type in instruction_types | {"F07.P03.C04"})
                                   or (kind == "existing_source_derivation"
                                       and target_type in instruction_types | {"F10.P06.C01"})
                                   or (kind == "related_existing_variant"
                                       and target_type in {"F07.P03.C04", "F10.P02.C06"})))
            elif source_kind == "fix":
                compatible = ("F10" in loc["family_ids"] and "F10.P03" in loc["taxonomy_parent_ids"]
                              and ((kind in {"new_candidate_derivation", "existing_source_derivation"}
                                    and target_type in {f"F10.P03.C0{n}" for n in range(1, 7)})
                                   or (kind == "related_existing_variant"
                                       and target_type == "F10.P02.C01"
                                       and route["selector"] == "/legacy_band_fix_defaults/11")
                                   or (kind == "historical_instruction_route"
                                       and target_type in ({f"F10.P04.C0{n}" for n in range(1, 8)}
                                                           | {"F07.P03.C04", "F10.P02.C06",
                                                              "F10.P06.C01"}))))
            elif source_kind == "observation":
                compatible = ("F09" in loc["family_ids"] and "F09.P04" in loc["taxonomy_parent_ids"]
                              and target_type in {"F09.P04.C01", "F09.P04.C03"}
                              and kind == "new_candidate_derivation")
            elif human_action_source:
                compatible = (kind == "new_candidate_derivation"
                              and re.fullmatch(r"F03\.P0[1-6]\.C0[1-7]", target_type or "") is not None)
            require(member["artifact_id"] in versions and compatible
                    and member["production_admitted"] is False,
                    f"Incompatible route target: {lid}")
            raw = pointer(read_artifact(member["artifact_id"]), member["pointer"])
            original = (remediation_entry if remediation_source else
                        micro_entry if micro_source else
                        skill_entry if skill_source else
                        dictionary_entry if dictionary_source else pointer(raw_source, route["selector"]))
            if remediation_source:
                expected_profile = {"F10.P03.C05": "fix", "F10.P03.C01": "fix",
                                    "F10.P02.C01": "intervention", "F07.P03.C04": "workform"}[target_type]
                require(raw.get("profile_id") == expected_profile, f"Wrong remediation target profile: {lid}")
            if sid == "SRC-000007" and source_kind == "microdescriptor":
                require(raw.get("profile_id") == "observation_pattern"
                        and not raw.get("classification_refs"),
                        f"Historical descriptor must remain an observation pattern: {lid}")
            if micro_source:
                expected_profile = "definition" if micro_entry["group"] is None else "microstructure"
                require(raw.get("profile_id") == expected_profile, f"Wrong microstructure target profile: {lid}")
            if skill_source:
                expected_profile = "definition" if skill_entry["id"].startswith(("LSF-", "TSF-")) else "human_action"
                require(raw.get("profile_id") == expected_profile, f"Wrong skill target profile: {lid}")
            if dictionary_source:
                require(raw.get("profile_id") == "definition" and not raw.get("classification_refs"),
                        f"Historical dictionary must remain a definition: {lid}")
            if human_action_source:
                require(isinstance(original, dict) and isinstance(original.get("word"), str)
                        and isinstance(original.get("definition"), str)
                        and raw.get("profile_id") == "human_action",
                        f"Invalid human-action source or target: {lid}")
            refs = [(aliases[(member["artifact_id"], ref["source_id"])]["source_id"], ref["selector"])
                    for ref in raw["provenance"]["source_refs"]]
            if sid in VERSIONED_RUBRIC_SOURCES | {"SRC-000001", "SRC-000059", "SRC-000052"} and target_type == "F14.P02.C02":
                require(raw.get("profile_id") == "definition" and not raw.get("classification_refs"),
                        f"Historical classification must remain a definition: {lid}")
            if kind == "new_candidate_derivation":
                require((source_kind in {"workform", "flag", "intervention_mode", "command", "fix", "observation"} or human_action_source or skill_source or micro_source or remediation_source or dictionary_source
                         or (sid == "SRC-000007" and source_kind == "microdescriptor")
                         or (sid in VERSIONED_RUBRIC_SOURCES | {"SRC-000001"} and source_kind == "rubric")
                         or (sid == "SRC-000059" and re.fullmatch(r"/rubrics/[0-9]+", loc["selector"]) is not None))
                        and (sid, loc["selector"]) in refs,
                        f"Unresolved derivation: {lid}")
            elif kind == "existing_source_derivation":
                # Resolve legacy identifiers only when they uniquely identify
                # this exact source activity; the canonical pointer is retained.
                require(source_kind in {"workform", "flag", "command", "fix"} and isinstance(original, dict),
                        f"Invalid existing derivation: {lid}")
                selectors = {loc["selector"]}
                if source_kind == "workform":
                    for key in ("id", "slug"):
                        value = original.get(key)
                        if isinstance(value, str) and value and sum(
                                isinstance(item, dict) and item.get(key) == value
                                for item in raw_source["workforms"]) == 1:
                            selectors.add(f"workforms[{key}={value}]")
                elif source_kind == "flag":
                    # Exact nested key, not a fuzzy match on a label.
                    parts = loc["selector"].split("/")
                    if (len(parts) == 4 and parts[:3] == ["", "flag_model", "meta_flag_definitions"]
                            and re.fullmatch(r"[A-Z][A-Z0-9_]*", parts[3])):
                        selectors.add(".".join(parts[1:]))
                elif source_kind == "command":
                    parts = loc["selector"].split("/")
                    if (len(parts) == 4 and parts[:3] == ["", "command_library", "command_profiles"]
                            and re.fullmatch(r"~1[A-Za-z0-9_-]+", parts[3])):
                        selectors.add("command_library.command_profiles./" + parts[3][2:])
                elif source_kind == "fix":
                    rubric, band = original.get("legacy_rubric_id"), original.get("legacy_band_id")
                    if (isinstance(rubric, str) and isinstance(band, str)
                            and re.fullmatch(r"[A-Za-z0-9_]+", rubric)
                            and re.fullmatch(r"[A-Za-z0-9_]+", band)
                            and sum(isinstance(item, dict)
                                    and (item.get("legacy_rubric_id"), item.get("legacy_band_id")) == (rubric, band)
                                    for item in raw_source["legacy_band_fix_defaults"]) == 1):
                        selectors.add(f"legacy_band_fix_defaults[legacy_rubric_id={rubric},legacy_band_id={band}]")
                require(any((sid, selector) in refs for selector in selectors),
                        f"Unresolved existing derivation: {lid}")
            elif kind == "related_existing_variant":
                require((source_kind in {"workform", "intervention_mode", "command", "fix"} or skill_source or remediation_source)
                        and all(ref_sid != sid for ref_sid, _ in refs),
                        f"Invalid related variant: {lid}")
            elif kind == "historical_category_route":
                activity_id = route["activity_locator_id"]
                require(loc["source_kind"] == "prompt_category"
                        and activity_id in rows and activity_id != lid,
                        f"Invalid historical category route: {lid}")
                activity = rows[activity_id]
                require(activity["disposition"] != "historical_category_route"
                        and locators[activity_id]["source_kind"] == "workform"
                        and "F07" in locators[activity_id]["family_ids"]
                        and activity["target_record_id"] == rid
                        and original["name"] == pointer(raw_source, activity["selector"])["name"],
                        f"Historical category does not match activity: {lid}")
            elif kind == "historical_instruction_route":
                instruction_id = route.get("instruction_locator_id")
                instruction = registered_routes.get(instruction_id)
                command = original.get("command")
                require(sid == "SRC-000004" and source_kind == "fix"
                        and isinstance(command, str) and re.fullmatch(r"/[A-Za-z0-9_-]+", command)
                        and instruction is not None
                        and instruction["source_id"] == "SRC-000002"
                        and locators[instruction_id]["source_kind"] == "command"
                        and source["source_version"] == sources[instruction["source_id"]]["source_version"]
                        and instruction["selector"] == "/command_library/command_profiles/~1" + command[1:]
                        and instruction["target_record_id"] == rid,
                        f"Historical fix does not match registered instruction: {lid}")
            elif kind in {"historical_exact_fix_route", "historical_exact_flag_route"}:
                prior = registered_routes[route["prior_locator_id"]]
                previous = pointer(read_artifact(sources[prior["source_id"]]["snapshot_artifact_id"]),
                                   prior["selector"])
                if kind == "historical_exact_fix_route":
                    band = registered_routes.get(route.get("rubric_band_locator_id"))
                    instruction = locators.get(route.get("instruction_locator_id"))
                    rubric = pointer(raw_source, loc["selector"].rsplit("/bands/", 1)[0])
                    fields = dict(fix_text=original["fix"], command=original["fix_ref"],
                                  didactic_principle=original["didactic_principle"])
                    require(previous.get("legacy_rubric_id") == rubric["rubric_id"]
                            and previous.get("legacy_band_id") == original["band_id"]
                            and all(previous.get(k) == v for k, v in fields.items())
                            and route.get("source_entry") == fields
                            and band is not None and band["source_id"] == sid
                            and band["selector"] == loc["selector"]
                            and band["disposition"] == "historical_band_definition_route"
                            and instruction is not None and instruction["source_id"] == sid
                            and instruction["source_kind"] == "command"
                            and instruction["selector"] == "/command_library/commands/~1" + fields["command"][1:]
                            and isinstance(pointer(raw_source, instruction["selector"]), str)
                            and instruction["id"] in rows
                            and rows[instruction["id"]]["source_entry"] == pointer(raw_source, instruction["selector"]),
                            f"Historical exact fix does not match source and versioned links: {lid}")
                else:
                    require(prior["selector"] == loc["selector"] and previous == original
                            and route.get("source_entry") == original,
                            f"Historical exact flag does not match source: {lid}")
            elif kind == "historical_versioned_command_route":
                require(versioned_rubrics and source_kind == "command"
                        and all(ref_sid != sid for ref_sid, _ in refs),
                        f"Historical command variant must reference separate existing knowledge: {lid}")
            elif kind == "historical_versioned_fix_route":
                band = registered_routes.get(route.get("rubric_band_locator_id"))
                instruction = registered_routes.get(route.get("instruction_locator_id"))
                fields = dict(fix_text=original["fix"], command=original["fix_ref"],
                              didactic_principle=original["didactic_principle"])
                # Some band fixes differ materially from their own linked command.
                # Preserve the source link but register the actual content separately.
                overrides = {"V4": "HIV-000010", "E1": "HIV-000011",
                             "B1": "WF-000113", "B4": "FIX-000009"}
                expected_target = overrides.get(original["band_id"],
                                                instruction["target_record_id"] if instruction else None)
                require(sid == "SRC-000009" and route.get("source_entry") == fields
                        and band is not None and band["source_id"] == sid
                        and band["selector"] == loc["selector"]
                        and band["disposition"] == "historical_band_definition_route"
                        and instruction is not None and instruction["source_id"] == sid
                        and locators[instruction["locator_id"]]["source_kind"] == "command"
                        and instruction["selector"] == "/command_library/commands/~1" + fields["command"][1:]
                        and rid == expected_target
                        and (original["band_id"] not in {"V4", "E1"} or (sid, loc["selector"]) in refs),
                        f"Historical Learn fix does not match source, versioned links or content target: {lid}")
            elif kind == "historical_dictionary_scope_route":
                parent = registered_routes.get(route.get("dictionary_locator_id"))
                same_meaning = {"kernhandeling": "core_learning_action",
                                "bewijs_van_leren": "learning_evidence",
                                "verantwoordelijkheid": "responsibility"}
                require(sid == "SRC-000067" and parent is not None
                        and parent["source_id"] == "SRC-000068"
                        and parent["disposition"] == "new_candidate_derivation"
                        and parent["target_record_id"] == rid
                        and same_meaning.get(original["id"]) == parent["source_entry"]["id"]
                        and (sid, loc["selector"]) in refs
                        and ("SRC-000068", parent["selector"]) in refs,
                        f"Historical sector term does not match registered dictionary meaning: {lid}")
            elif kind == "historical_band_observation_route":
                descriptor = registered_routes.get(route.get("observation_locator_id"))
                require(sid == "SRC-000001" and source_kind == "rubric_band" and descriptor is not None
                        and descriptor["source_id"] == "SRC-000007"
                        and descriptor["target_record_id"] == rid
                        and descriptor["source_entry"]["id"] == original["microdescriptor_ref"]
                        and descriptor["source_entry"]["band_id"] == original["id"]
                        and descriptor["source_entry"]["rubric_id"] == original["rubric_id"]
                        and raw.get("profile_id") == "observation_pattern"
                        and not raw.get("classification_refs"),
                        f"Historical band does not match registered descriptor: {lid}")
            elif kind == "historical_band_definition_route":
                parent = registered_routes.get(route.get("rubric_locator_id"))
                selector = loc["selector"].rsplit("/bands/", 1)[0]
                require(sid in VERSIONED_RUBRIC_SOURCES | {"SRC-000059"}
                        and parent is not None and parent["source_id"] == sid
                        and parent["selector"] == selector and parent["target_record_id"] == rid
                        and parent["disposition"] == "new_candidate_derivation"
                        and (sid, selector) in refs,
                        f"Historical band does not match its versioned definition: {lid}")
            elif kind == "historical_registry_route":
                parent = registered_routes.get(route.get("rubric_locator_id"))
                require(sid == "SRC-000052" and parent is not None and parent["source_id"] == "SRC-000001"
                        and parent["target_record_id"] == rid and parent["disposition"] == "new_candidate_derivation"
                        and original["module"] == sources["SRC-000001"]["provenance"]["path"]
                        and original["id"] == parent["source_entry"]["id"]
                        and original["name"] == parent["source_entry"]["name"]
                        and original["perspective"] == parent["source_entry"]["perspective"]
                        and original["band_count"] == len(parent["source_entry"]["bands"])
                        and raw_source["version"] == sources["SRC-000001"]["source_version"]
                        and ("SRC-000001", parent["selector"]) in refs,
                        f"Historical registry does not match versioned rubric: {lid}")
            elif kind == "historical_didactic_variant_route":
                require(sid in {"SRC-000054", "SRC-000059"} and all(ref_sid != sid for ref_sid, _ in refs),
                        f"Historical variant must point to separate existing knowledge: {lid}")
            else:
                raise ValueError(f"Unknown source-route disposition: {lid}")
            result.append(dict(locator_id=lid, target_record_id=rid, disposition=kind,
                               artifact_id=aid, pointer=f"/routes/{index}"))
            member.setdefault("historical_locator_ids", []).append(lid)
            registered_routes[lid] = route
    return result


def build_source_reviews(reg, arts, sources, locators, routes, read_artifact, read_text_artifact=None):
    """Index historical metadata and model statements without assigning a knowledge target."""
    declared = reg["inputs"].get("source_review_artifact_ids", [])
    actual = {aid for aid, artifact in arts.items()
              if (artifact["publication_path"] or "").startswith("knowledge/candidates/")
              and artifact["publication_path"].endswith(("/metadata-review.json", "/model-review.json"))}
    require(len(declared) == len(set(declared)) and set(declared) == actual,
            "Undeclared or missing source-review input")
    used = {r["locator_id"] for r in routes}
    output = []
    for aid in declared:
        doc = read_artifact(aid)
        sid = doc["source_id"]
        yaml_sources = {"SRC-000076", "SRC-000077", "SRC-000078"}
        model_pattern = MODEL_REVIEW_SELECTORS.get(sid)
        require(doc["schema_version"] == "1.0"
                and (model_pattern is not None or sid in (yaml_sources | {"SRC-000058", "SRC-000051"}))
                and arts[aid]["publication_path"].endswith(
                    "/model-review.json" if model_pattern else "/metadata-review.json"),
                "Unsupported historical metadata review")
        source = sources[sid]
        snap = source["snapshot_artifact_id"]
        require(doc["source_artifact_id"] == snap and source["availability"] == "local"
                and doc["source_blob_sha"] == source["provenance"]["blob_sha"]
                and arts[snap]["publication_blob_sha"] == doc["source_blob_sha"],
                "Stale source-review snapshot")
        rows = unique(doc["reviews"], "locator_id", "source reviews")
        require(set(rows) == {lid for lid, row in locators.items() if row["source_id"] == sid},
                "Incomplete historical metadata review")
        if sid in yaml_sources:
            require(read_text_artifact is not None, f"Missing metadata text reader: {sid}")
            original = read_text_artifact(snap)
        else:
            original = read_artifact(snap)
        for n, (lid, row) in enumerate(rows.items()):
            loc = locators[lid]
            selector = loc["selector"]
            if sid in yaml_sources:
                entry = historical_yaml_record(original, selector)
                supported_selector = (loc["taxonomy_parent_ids"] == (["F14.P04"] if sid == "SRC-000078" else ["F14.P05"]))
            elif model_pattern:
                supported_selector = re.fullmatch(model_pattern, selector) is not None
                entry = pointer(original, selector)
            else:
                pattern = (r"/legacy_to_gamma_rubrics/[0-9]+" if sid == "SRC-000051"
                           else r"/(source_manifest|modules|runtime_exports|review_artifacts)/[0-9]+")
                supported_selector = re.fullmatch(pattern, selector) is not None
                entry = pointer(original, selector)
            require(lid not in used and row["source_id"] == sid and row["selector"] == selector
                    and supported_selector
                    and row["source_blob_sha"] == doc["source_blob_sha"]
                    and row["source_entry"] == entry
                    and row["disposition"] == ("historical_model_only" if model_pattern else "historical_metadata_only")
                    and "target_record_id" not in row and row["production_admitted"] is False
                    and isinstance(row["basis"], str) and row["basis"].strip(),
                    f"Invalid historical {'model' if model_pattern else 'metadata'} review: {lid}")
            used.add(lid)
            output.append(dict(locator_id=lid, disposition=row["disposition"], artifact_id=aid,
                               pointer=f"/reviews/{n}"))
    return output


def build(reg, archive, root=ROOT, check_hashes=True):
    require(reg["schema_version"] == "1.0-candidate", "Unsupported registry schema")
    arts = unique(reg["artifacts"], "id", "artifacts")
    sources = unique(reg["sources"], "id", "sources")
    collections = unique(reg["collections"], "id", "collections")
    locators = unique(archive["locators"], "id", "archive locators")
    for group, prefix in ((arts, "ART"), (sources, "SRC"), (collections, "COL"), (locators, "LOC")):
        require(all(re.fullmatch(prefix + r"-[0-9]{6}", k) for k in group), f"Invalid {prefix} namespace")
    require(all(a["origin"] in ("source_snapshot", "publication_native") for a in arts.values()), "Unknown artifact origin")
    baseline = [a for a in arts.values() if a["origin"] == "source_snapshot"]
    require(len(baseline) == reg["source_snapshot"]["artifact_count"], "Source inventory count mismatch")
    old_paths = unique([{"path": a["provenance"]["path"], "item": a} for a in baseline], "path", "original file paths")
    current_paths = unique([{"path": a["publication_path"], "item": a} for a in arts.values() if a["publication_path"]], "path", "publication file paths")
    local_paths = set()
    cache = {}

    def local_artifact(aid):
        require(aid in arts, f"Unknown artifact: {aid}")
        a = arts[aid]
        require(a["availability"] in ("local_exact", "local_revised"), f"Artifact not locally available: {aid}")
        return safe_path(root, a["publication_path"])

    def read_artifact(aid):
        if aid not in cache:
            cache[aid] = load(local_artifact(aid))
        return cache[aid]

    def by_old_path(path):
        path = path if path.startswith("knowledge/") else "knowledge/" + path
        if path in old_paths:
            item = old_paths[path]["item"]
            require(path not in current_paths or current_paths[path]["item"]["id"] == item["id"], f"Ambiguous source/publication path: {path}")
            return item["id"]
        require(path in current_paths, f"Unregistered input path: {path}")
        return current_paths[path]["item"]["id"]

    for aid, a in arts.items():
        old = a["provenance"]["blob_sha"]
        require(re.fullmatch(r"[a-f0-9]{40}", old) is not None, f"Invalid source hash: {aid}")
        if a["availability"] == "retained_in_source_archive":
            require(a["publication_path"] is None and a["publication_blob_sha"] is None, f"Archive-only artifact has a local path: {aid}")
        else:
            p = local_artifact(aid)
            require(p not in local_paths, f"Duplicate local artifact path: {p}")
            local_paths.add(p)
            new = a["publication_blob_sha"]
            require(re.fullmatch(r"[a-f0-9]{40}", new) is not None, f"Invalid publication hash: {aid}")
            require((old == new) == (a["availability"] == "local_exact"), f"Wrong revision status: {aid}")
            if check_hashes:
                require(blob(p) == new, f"Publication hash mismatch: {aid} {p.name}")

    check_registered_payloads(root, local_paths)

    old_sources = {}
    for sid, s in sources.items():
        original = s["provenance"]["original_id"]
        if original is not None:
            require(original not in old_sources, f"Duplicate source registration alias: {original}")
            old_sources[original] = sid
        for aid in (s["snapshot_artifact_id"], s["manifest_artifact_id"], s["rights"]["evidence_artifact_id"], s["provenance"]["manifest_artifact_id"], s["provenance"]["index_artifact_id"]):
            require(aid is None or aid in arts, f"Unknown source artifact: {sid} {aid}")
        aid = s["snapshot_artifact_id"]
        mid = s["manifest_artifact_id"]
        if aid:
            require(s["provenance"]["blob_sha"] == arts[aid]["provenance"]["blob_sha"], f"Wrong source snapshot identity: {sid}")
        expected = "local" if any(x and arts[x]["availability"] == "local_exact" for x in (aid, mid)) else ("retained_in_source_archive" if aid else "reference_only")
        require(s["availability"] == expected, f"Wrong source availability: {sid}")
        require(s["rights"]["redistribution_status"] == "not_generally_cleared", f"Unreviewed rights promotion: {sid}")

    for cid, c in collections.items():
        require(len(c["artifact_ids"]) == len(set(c["artifact_ids"])), f"Repeated collection artifact: {cid}")
        require(all(aid in arts for aid in c["artifact_ids"]), f"Unknown collection artifact: {cid}")

    families = []
    for p in ("families-01-07.json", "families-08-14.json"):
        families.extend(load(root / "knowledge/register" / p)["families"])
    family_ids = {f["id"] for f in families}
    parent_ids = {p["id"] for f in families for p in f["parents"]}
    type_ids = {x["type_id"] for x in load(root / "knowledge/register/record-type-profile-status.json")["records"]}
    predicates = {x["id"] for x in load(root / "knowledge/register/relations.json")["relations"]}

    archive_ref_status = Counter()
    line_cache = {}
    for lid, x in locators.items():
        require(x["source_id"] in sources, f"Unknown historical source: {lid}")
        require(isinstance(x["selector"], str) and x["selector"], f"Missing source locator: {lid}")
        require(x["provenance"]["locator_artifact_id"] in arts, f"Missing locator provenance: {lid}")
        require(set(x["family_ids"]) <= family_ids and set(x["taxonomy_parent_ids"]) <= parent_ids and set(x["candidate_type_ids"]) <= type_ids, f"Unknown taxonomy route: {lid}")
        require(x["production_admitted"] is False, f"Historical source incorrectly admitted: {lid}")
        snap = sources[x["source_id"]]["snapshot_artifact_id"]
        selector = x["selector"]
        if snap and arts[snap]["availability"] == "local_exact":
            if selector.startswith("/"):
                pointer(read_artifact(snap), selector)
                archive_ref_status["archive_json_pointer_resolved"] += 1
            elif re.fullmatch(r"L[1-9][0-9]*", selector):
                if snap not in line_cache:
                    line_cache[snap] = local_artifact(snap).read_text(encoding="utf-8").splitlines()
                require(int(selector[1:]) <= len(line_cache[snap]), f"Unresolved archive line selector: {lid}")
                archive_ref_status["archive_line_resolved"] += 1
            else:
                archive_ref_status["archive_unresolved"] += 1
        else:
            archive_ref_status["archive_unresolved"] += 1

    aliases = {}
    for x in reg["aliases"]:
        key = (x["batch_artifact_id"], x["alias"])
        require(key not in aliases and x["source_id"] in sources and key[0] in arts, f"Invalid scoped source alias: {key}")
        s = sources[x["source_id"]]
        require(x["source_blob_sha"] == s["provenance"]["blob_sha"], f"Wrong alias source hash: {key}")
        direct = (x["source_repository_as_recorded"], x["source_path_as_recorded"]) == (s["provenance"]["repository"], s["provenance"]["path"])
        artifact = arts.get(s["snapshot_artifact_id"])
        via_snapshot = artifact and x["source_repository_as_recorded"] == reg["source_snapshot"]["repository"] and x["source_path_as_recorded"] == artifact["provenance"]["path"]
        require(direct or via_snapshot, f"Wrong alias origin: {key}")
        aliases[key] = x

    records = []
    relations = []
    inputs = reg["inputs"]
    links = read_artifact(inputs["curriculum_links_artifact_id"])
    for x in links["records"]:
        aid = by_old_path(x["record_path"])
        raw = pointer(read_artifact(aid), x["pointer"])
        require(raw["id"] == x["id"], f"Wrong curriculum record pointer: {x['id']}")
        require(x["source_id"] in old_sources and x["type_id"] in type_ids, f"Unknown curriculum source/type: {x['id']}")
        require(raw.get("edition", x["edition"]) == x["edition"], f"Wrong curriculum edition: {x['id']}")
        require(x["profile_admission"] == "not_admitted", f"Unexpected curriculum admission: {x['id']}")
        records.append(dict(id=x["id"], kind="curriculum_record", artifact_id=aid, pointer=x["pointer"], source_ids=[old_sources[x["source_id"]]], type_id=x["type_id"], edition=x["edition"], status=x["status"], production_admitted=False))
    for x in links["relations"]:
        aid = by_old_path(x["record_path"])
        raw = pointer(read_artifact(aid), x["pointer"])
        require(raw["id"] == x["id"] and raw["source_goal_id"] == x["subject_id"] and raw["target_goal_id"] == x["object_id"], f"Wrong curriculum comparison pointer: {x['id']}")
        require(raw["relation_type"] == x["source_relation_type"], f"Wrong curriculum comparison meaning: {x['id']}")
        relations.append(dict(id=x["id"], kind="curriculum_comparison", artifact_id=aid, pointer=x["pointer"], subject_id=x["subject_id"], object_id=x["object_id"], predicate=x.get("master_predicate_candidate"), source_relation_type=x["source_relation_type"], status=x["status"], production_admitted=False))

    for mid in inputs["section_manifest_artifact_ids"]:
        m = read_artifact(mid)
        sid = old_sources[m["source_id"]]
        require(sources[sid]["manifest_artifact_id"] == mid, f"Wrong source manifest: {sid}")
        parent = str(Path(arts[mid]["provenance"]["path"]).parent)
        for n, x in enumerate(m["records"]):
            aid = by_old_path(parent + "/" + x["path"])
            raw = read_artifact(aid)
            require(raw["id"] == x["id"] and raw["source_id"] == m["source_id"], f"Wrong source section: {x['id']}")
            records.append(dict(id=f"SEC:{sid}:{x['id']}", kind="source_section", artifact_id=aid, pointer="", source_ids=[sid], type_id=None, edition=sources[sid]["source_version"], status="preserved_source_section", manifest_artifact_id=mid, manifest_pointer=f"/records/{n}", source_section_id=x["id"], production_admitted=False))

    declared_batches = set(inputs["candidate_batch_artifact_ids"])
    require(len(declared_batches) == len(inputs["candidate_batch_artifact_ids"]), "Duplicate candidate batch declaration")
    actual_batches = set()
    for aid, a in arts.items():
        p = a["publication_path"]
        if p and p.startswith("knowledge/candidates/") and p.endswith(".json"):
            candidate = read_artifact(aid)
            if isinstance(candidate, dict) and {"batch_id", "records", "relations", "sources"} <= candidate.keys():
                actual_batches.add(aid)
    require(declared_batches == actual_batches, "Undeclared or missing candidate batch")

    seen_aliases = set()
    source_ref_status = Counter()
    for aid in inputs["candidate_batch_artifact_ids"]:
        batch = read_artifact(aid)
        require(batch["status"] == "candidate", f"Unexpected candidate status: {aid}")
        b_sources = unique(batch["sources"], "id", "batch source aliases")
        b_records = unique(batch["records"], "id", "batch records")
        for alias, x in b_sources.items():
            key = (aid, alias)
            require(key in aliases, f"Unregistered batch source alias: {key}")
            y = aliases[key]
            require((x["blob_sha"], x["repository"], x["path"], x.get("version")) == (y["source_blob_sha"], y["source_repository_as_recorded"], y["source_path_as_recorded"], y["source_version_as_recorded"]), f"Batch alias metadata mismatch: {key}")
            seen_aliases.add(key)
        for n, x in enumerate(batch["records"]):
            require(x["type_id"] in type_ids, f"Unknown candidate type: {x['id']}")
            ss = []
            for ref in x["provenance"]["source_refs"]:
                key = (aid, ref["source_id"])
                require(key in aliases, f"Unknown candidate source alias: {x['id']}")
                sid = aliases[key]["source_id"]
                if sid not in ss:
                    ss.append(sid)
                source = sources[sid]
                snap = source["snapshot_artifact_id"]
                selector = ref["selector"]
                if snap and source["availability"] == "local" and selector.startswith("/"):
                    pointer(read_artifact(snap), selector)
                    source_ref_status["local_pointer_resolved"] += 1
                elif snap and source["availability"] == "local" and sid in {"SRC-000086", "SRC-000087", "SRC-000088"}:
                    historical_skill_entry(local_artifact(snap).read_text(encoding="utf-8"), selector)
                    source_ref_status["local_line_resolved"] += 1
                elif snap and source["availability"] == "local" and sid in MICROSTRUCTURE_SOURCES:
                    historical_microstructure_entry(local_artifact(snap).read_text(encoding="utf-8"), selector, sid)
                    source_ref_status["local_line_resolved"] += 1
                elif snap and source["availability"] == "local" and sid == "SRC-000085":
                    historical_remediation_entry(local_artifact(snap).read_text(encoding="utf-8"), selector)
                    source_ref_status["local_line_resolved"] += 1
                elif snap and source["availability"] == "local" and sid in {"SRC-000067", "SRC-000068"}:
                    historical_yaml_record(local_artifact(snap).read_text(encoding="utf-8"), selector)
                    source_ref_status["local_line_resolved"] += 1
                elif snap and source["availability"] == "local" and sid in LEGACY_PILOT_SELECTORS:
                    verify_legacy_pilot_selector(read_artifact(snap), sid, selector)
                    source_ref_status["legacy_pilot_selector_resolved"] += 1
                else:
                    source_ref_status["not_locally_resolved"] += 1
            require(ss, f"Missing candidate source provenance: {x['id']}")
            records.append(dict(id=x["id"], kind="candidate_record", artifact_id=aid, pointer=f"/records/{n}", source_ids=ss, type_id=x["type_id"], edition=None, status="candidate_not_admitted", production_admitted=False))
        for n, x in enumerate(batch["relations"]):
            require(x["subject_id"] in b_records and x["object_id"] in b_records and x["predicate"] in predicates, f"Invalid batch relation: {x['id']}")
            relations.append(dict(id=x["id"], kind="candidate_relation", artifact_id=aid, pointer=f"/relations/{n}", subject_id=x["subject_id"], object_id=x["object_id"], predicate=x["predicate"], source_relation_type=None, status=x["review_status"], production_admitted=False))
    require(seen_aliases == set(aliases), "Unused or unregistered batch aliases")

    known = unique(records, "id", "combined records")
    relations.extend(build_cross_batch_relations(reg, arts, known, predicates, relations, read_artifact))
    unique(relations, "id", "combined relations")
    for e in relations:
        require(e["subject_id"] in known and e["object_id"] in known, f"Unresolved combined relation: {e['id']}")
        require(e["predicate"] is None or e["predicate"] in predicates, f"Unknown predicate: {e['id']}")
    decision_aid = inputs["identity_decisions_artifact_id"]
    decisions = read_artifact(decision_aid)
    memberships, anchors = normalize_index(decisions, known, read_artifact, arts, sources, declared_batches)
    for rid, membership in memberships.items():
        known[rid]["normalization"] = membership
    for rid, nid in anchors.items():
        known[rid]["normalization"] = {"identity_id": nid, "role": "canonical_curriculum_record"}
    source_routes = build_source_routes(reg, arts, sources, locators, known, aliases, read_artifact,
                                        lambda aid: local_artifact(aid).read_text(encoding="utf-8"))
    source_reviews = build_source_reviews(reg, arts, sources, locators, source_routes, read_artifact,
                                          lambda aid: local_artifact(aid).read_text(encoding="utf-8"))
    catalogue = dict(schema_version="1.0-candidate", registry_version=reg["registry_version"], records=records, relations=relations, source_locator_ids=list(locators), source_ids=list(sources), collection_ids=list(collections),
                     normalization=dict(artifact_id=decision_aid, revision=decisions["revision"], comparison_ids=[c["id"] for c in decisions["comparisons"]], identity_ids=[i["id"] for i in decisions["identities"]]),
                     source_routes=source_routes, source_reviews=source_reviews)
    return catalogue, {**source_ref_status, **archive_ref_status}


def verify(reg, archive, stored, root=ROOT, check_hashes=True):
    expected, ref_status = build(reg, archive, root, check_hashes)
    require(expected == stored, "Derived catalogue differs from registered inputs; regenerate it")
    return expected, ref_status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--lookup", metavar="ID")
    mode.add_argument("--family", metavar="F01")
    args = parser.parse_args()
    reg, archive = load(INDEX / "registry.json"), load(INDEX / "archive-locators.json")
    if args.write:
        cat, _ = build(reg, archive)
        (INDEX / "catalog.json").write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    cat, status = verify(reg, archive, load(INDEX / "catalog.json"))
    if args.lookup:
        decision_art = next(a for a in reg["artifacts"] if a["id"] == cat["normalization"]["artifact_id"])
        decisions = load(safe_path(ROOT, decision_art["publication_path"]))
        for rows in (cat["records"], cat["relations"], reg["sources"], reg["artifacts"], reg["collections"], archive["locators"], decisions["comparisons"], decisions["identities"]):
            for row in rows:
                if row["id"] == args.lookup:
                    if row["id"].startswith("LOC-"):
                        route = next((r for r in cat["source_routes"] if r["locator_id"] == row["id"]), None)
                        if route is not None:
                            row = {**row, "source_route": route}
                        review = next((r for r in cat["source_reviews"] if r["locator_id"] == row["id"]), None)
                        if review is not None:
                            row = {**row, "source_review": review}
                    print(json.dumps(row, ensure_ascii=False, indent=2))
                    return
        raise SystemExit("Unknown ID")
    if args.family:
        require(re.fullmatch(r"F(0[1-9]|1[0-4])", args.family) is not None, "Unknown family")
        rows = [r for r in cat["records"] if (r["type_id"] or "").startswith(args.family + ".")]
        rows += [r for r in archive["locators"] if args.family in r["family_ids"]]
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    print(json.dumps(dict(records=Counter(r["kind"] for r in cat["records"]), relations=Counter(r["kind"] for r in cat["relations"]), sources=len(reg["sources"]), artifacts=len(reg["artifacts"]), locators=len(archive["locators"]), candidate_source_references={k:v for k,v in status.items() if not k.startswith("archive_")},
                          archive_source_references={k:v for k,v in status.items() if k.startswith("archive_")}), indent=2))


if __name__ == "__main__":
    main()
