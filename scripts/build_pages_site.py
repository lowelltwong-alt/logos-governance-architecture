#!/usr/bin/env python3
"""Build the public GitHub Pages landing page from governed claim objects.

object_type: pages_site_builder
trust_zone: proposed
lifecycle_status: active
provenance_note: Created 2026-12-09 by Claude under task T960 at the owner's request.
reason_for_inclusion: The Pages site had no index page. This builder renders one
  from data/claims so the public demo can never drift from the governed records.

The page is a read-only projection. It copies each claim's epistemic status,
trust zone and review status verbatim and grants no authority: a claim shown
here is exactly as proposed or unreviewed as its YAML record says.

Usage:
    python scripts/build_pages_site.py --out _site
    python scripts/build_pages_site.py --check     # validate inputs only
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
CLAIMS_DIR = ROOT / "data" / "claims"
TEMPLATE = ROOT / "scripts" / "pages_site_template.html"
DATA_MARKER = "/*__LOGOS_SITE_DATA__*/"
REPO_URL = "https://github.com/lowelltwong-alt/logos-governance-architecture"

REQUIRED_CLAIM_KEYS = (
    "claim_id",
    "subject",
    "predicate",
    "object",
    "epistemic_status",
    "trust_zone",
    "review_status",
    "evidence_refs",
    "source_basis",
    "lineage",
    "ai_usage_posture",
    "reviewer",
    "notes",
)

# Display order of node kinds, from source evidence down to application.
KIND_LAYERS = {
    "witness": (0, "Manuscript witness"),
    "translation": (0, "Translation"),
    "term": (0, "Original-language term"),
    "text": (1, "Scripture text"),
    "biblical_theme": (2, "Biblical theme"),
    "concept": (3, "Concept"),
    "doctrine": (3, "Doctrine"),
    "application": (4, "AI governance application"),
}

SMALL_WORDS = {"of", "and", "the", "in", "to", "for"}
UPPER_WORDS = {"ai", "esv", "mt"}


class SiteBuildError(ValueError):
    """Raised when an input record cannot be projected faithfully."""


def node_kind(node_id: str) -> str:
    kind = node_id.split(".", 1)[0]
    if kind not in KIND_LAYERS:
        raise SiteBuildError(f"unknown node kind {kind!r} in {node_id!r}")
    return kind


def _title(words: str) -> str:
    out = []
    for i, word in enumerate(words.replace("_", " ").split()):
        if word in UPPER_WORDS:
            out.append(word.upper())
        elif i and word in SMALL_WORDS:
            out.append(word)
        else:
            out.append(word.capitalize())
    return " ".join(out)


def node_label(node_id: str) -> str:
    """Readable label derived only from the stable ID (labels are not identity)."""
    kind, rest = node_id.split(".", 1)
    if kind == "text":
        parts = rest.split(".")
        if len(parts) == 3:
            return f"{_title(parts[0])} {parts[1]}:{parts[2]}"
        return _title(rest.replace(".", " "))
    if kind == "application":
        return _title(rest.split(".")[-1])
    if kind == "term":
        return rest.split(".")[-1]
    if kind in ("translation", "witness"):
        return rest.upper()
    return _title(rest.replace(".", " "))


def load_claims(claims_dir: pathlib.Path = CLAIMS_DIR) -> list[dict]:
    claims = []
    seen = set()
    for path in sorted(claims_dir.glob("claim.*.yaml")):
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(record, dict):
            raise SiteBuildError(f"{path.name}: not a mapping")
        missing = [key for key in REQUIRED_CLAIM_KEYS if key not in record]
        if missing:
            raise SiteBuildError(f"{path.name}: missing {', '.join(missing)}")
        if record["claim_id"] != path.stem:
            raise SiteBuildError(f"{path.name}: claim_id does not match file name")
        if record["claim_id"] in seen:
            raise SiteBuildError(f"{path.name}: duplicate claim_id")
        seen.add(record["claim_id"])
        node_kind(record["subject"])
        node_kind(record["object"])
        claim = {key: record[key] for key in REQUIRED_CLAIM_KEYS}
        claim["path"] = path.relative_to(claims_dir.parent.parent).as_posix()
        claims.append(claim)
    if not claims:
        raise SiteBuildError(f"no claim records found in {claims_dir}")
    return claims


def build_data(claims: list[dict]) -> dict:
    nodes = {}
    for claim in claims:
        for node_id in (claim["subject"], claim["object"]):
            kind = node_kind(node_id)
            layer, kind_label = KIND_LAYERS[kind]
            nodes[node_id] = {
                "id": node_id,
                "kind": kind,
                "kind_label": kind_label,
                "layer": layer,
                "label": node_label(node_id),
            }
    applications = sorted(n for n, v in nodes.items() if v["kind"] == "application")
    if not applications:
        raise SiteBuildError("no application nodes: nothing to trace")
    return {
        "repo_url": REPO_URL,
        "nodes": nodes,
        "claims": claims,
        "applications": applications,
    }


def trace(data: dict, application: str) -> list[dict]:
    """Every claim that the application rests on, directly or indirectly."""
    wanted, frontier, found = {application}, [application], []
    seen_claims = set()
    while frontier:
        target = frontier.pop()
        for claim in data["claims"]:
            if claim["object"] == target and claim["claim_id"] not in seen_claims:
                seen_claims.add(claim["claim_id"])
                found.append(claim)
                if claim["subject"] not in wanted:
                    wanted.add(claim["subject"])
                    frontier.append(claim["subject"])
    return sorted(found, key=lambda c: c["claim_id"])


def render(data: dict, template_path: pathlib.Path = TEMPLATE) -> str:
    template = template_path.read_text(encoding="utf-8")
    if template.count(DATA_MARKER) != 1:
        raise SiteBuildError("template must contain the data marker exactly once")
    payload = json.dumps(data, ensure_ascii=False, sort_keys=True)
    payload = payload.replace("</", "<\\/")
    return template.replace(DATA_MARKER, payload)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--out", type=pathlib.Path, help="output directory")
    parser.add_argument("--check", action="store_true", help="validate only")
    args = parser.parse_args(argv)
    if not args.check and args.out is None:
        parser.error("give --out DIR or --check")
    try:
        data = build_data(load_claims())
        html = render(data)
    except SiteBuildError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if args.out is not None:
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / "index.html").write_text(html, encoding="utf-8")
        (args.out / "logos-claims.json").write_text(
            json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
    print(
        f"OK: {len(data['claims'])} claims, {len(data['nodes'])} nodes, "
        f"{len(data['applications'])} traceable applications"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
