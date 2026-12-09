from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from scripts import build_pages_site as site


def test_real_claims_build_and_keep_statuses_verbatim(tmp_path: Path) -> None:
    assert site.main(["--out", str(tmp_path)]) == 0
    data = json.loads((tmp_path / "logos-claims.json").read_text(encoding="utf-8"))
    for claim in data["claims"]:
        record = yaml.safe_load((site.ROOT / claim["path"]).read_text(encoding="utf-8"))
        for key in ("epistemic_status", "trust_zone", "review_status", "reviewer"):
            assert claim[key] == record[key]
    html = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert site.DATA_MARKER not in html
    assert "grants no authority" in html


def test_every_application_traces_back_to_a_scripture_text() -> None:
    data = site.build_data(site.load_claims())
    assert data["applications"]
    for application in data["applications"]:
        subjects = {claim["subject"] for claim in site.trace(data, application)}
        assert any(site.node_kind(subject) == "text" for subject in subjects), application


def test_labels_come_from_ids() -> None:
    assert site.node_label("text.genesis.1.26-28") == "Genesis 1:26-28"
    assert site.node_label("biblical_theme.image_of_god") == "Image of God"
    assert site.node_label("witness.mt") == "MT"


def _write(directory: Path, name: str, **overrides: object) -> None:
    record = {key: "x" for key in site.REQUIRED_CLAIM_KEYS}
    record.update(claim_id=name, subject="text.genesis.1.1", object="application.demo.rule")
    record.update(overrides)
    for key in [k for k, v in record.items() if v is None and k != "reviewer"]:
        del record[key]
    (directory / f"{name}.yaml").write_text(yaml.safe_dump(record), encoding="utf-8")


@pytest.mark.parametrize(
    "overrides",
    [
        {"review_status": None},
        {"claim_id": "claim.other"},
        {"subject": "rumor.somewhere"},
    ],
)
def test_bad_records_fail_closed(tmp_path: Path, overrides: dict) -> None:
    claims = tmp_path / "data" / "claims"
    claims.mkdir(parents=True)
    _write(claims, "claim.demo", **overrides)
    with pytest.raises(site.SiteBuildError):
        site.load_claims(claims)


def test_script_data_cannot_break_out_of_the_script_tag(tmp_path: Path) -> None:
    claims = tmp_path / "data" / "claims"
    claims.mkdir(parents=True)
    _write(claims, "claim.demo", notes="</script><script>alert(1)</script>")
    html = site.render(site.build_data(site.load_claims(claims)))
    assert "</script><script>alert(1)" not in html
