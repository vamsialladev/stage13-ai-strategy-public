"""Tests for tools/portfolio_score.py and tools/check_links.py."""

from __future__ import annotations

from pathlib import Path

import check_links as cl
import portfolio_score as ps
import pytest


def case(cid: str, value: int, feasibility: int, risk: int) -> dict:
    return {
        "id": cid, "name": f"case {cid}", "value": value, "feasibility": feasibility, "risk": risk,
        "sourcing": "Build", "verdict": "Run", "state": "x",
    }  # fmt: skip


def test_priority_is_value_times_feasibility_times_six_minus_risk() -> None:
    assert ps.priority(case("U01", 5, 4, 1)) == 100
    assert ps.priority(case("U02", 5, 5, 5)) == 25
    assert ps.priority(case("U03", 5, 5, 1)) == 125


@pytest.mark.parametrize("bad", [(0, 3, 3), (3, 6, 3), (3, 3, 0)])
def test_a_score_outside_one_to_five_is_refused(bad: tuple[int, int, int]) -> None:
    with pytest.raises(ValueError, match="must be 1 to 5"):
        ps.priority(case("U01", *bad))


def test_ranking_puts_the_higher_priority_first_and_breaks_ties_by_lower_risk() -> None:
    cases = [case("U01", 4, 4, 2), case("U02", 5, 4, 1), case("U03", 4, 5, 1), case("U04", 2, 2, 5)]
    assert [c["id"] for c in ps.ranked(cases)] == ["U02", "U03", "U01", "U04"]


def test_high_risk_sinks_a_valuable_candidate() -> None:
    assert ps.priority(case("U13", 5, 5, 5)) < ps.priority(case("U06", 3, 5, 1))


def test_a_shift_moves_each_score_one_point_and_stays_within_one_to_five() -> None:
    assert ps.shifted(case("U01", 3, 3, 3), "low") == case("U01", 2, 2, 4)
    assert ps.shifted(case("U01", 3, 3, 3), "high") == case("U01", 4, 4, 2)
    assert ps.shifted(case("U01", 3, 3, 3), "base") == case("U01", 3, 3, 3)
    assert ps.shifted(case("U01", 1, 5, 5), "low") == case("U01", 1, 4, 5)  # value and risk are already at the edge
    assert ps.shifted(case("U01", 5, 5, 1), "high") == case("U01", 5, 5, 1)


def test_sensitivity_re_scores_one_candidate_and_leaves_the_others_at_base() -> None:
    cases = [case("U01", 4, 4, 2), case("U02", 3, 3, 3), case("U03", 2, 2, 4)]
    rows = {row["id"]: row for row in ps.sensitivity(cases)}
    assert (rows["U02"]["low_priority"], rows["U02"]["base_priority"], rows["U02"]["high_priority"]) == (8, 27, 64)
    assert (rows["U02"]["low_rank"], rows["U02"]["base_rank"], rows["U02"]["high_rank"]) == (2, 2, 2)  # 8 = U03's 8, lower id wins
    assert rows["U03"]["high_rank"] == 3  # 3 x 3 x 3 = 27 ties U02 at the same risk; U02 wins on id
    assert rows["U01"]["low_rank"] == 1  # 3 x 3 x 3 = 27 ties U02; U01 wins on id


def test_no_refusal_in_the_real_portfolio_is_one_point_from_the_top_half() -> None:
    cases = ps.load()
    rows = {row["id"]: row for row in ps.sensitivity(cases)}
    refused = [c["id"] for c in cases if c["verdict"] in {"Won't do", "Stop"}]
    assert refused == ["U11", "U13", "U14"]
    assert all(rows[cid]["high_rank"] >= 10 for cid in refused)


def test_the_real_portfolio_has_ten_to_fifteen_candidates_and_every_field() -> None:
    cases = ps.load()
    assert 10 <= len(cases) <= 15
    for item in cases:
        assert {"id", "name", "value", "feasibility", "risk", "sourcing", "verdict", "state"} <= set(item)


def test_a_candidate_missing_from_the_portfolio_document_is_reported(tmp_path: Path) -> None:
    doc = tmp_path / "02.md"
    doc.write_text("U01 is here.", "utf-8")
    assert ps.missing_from_doc([case("U01", 3, 3, 3), case("U02", 3, 3, 3)], doc) == ["U02"]


def test_the_stored_ranking_matches_and_the_portfolio_names_every_candidate(capsys: pytest.CaptureFixture) -> None:
    assert ps.main(["--check"]) == 0
    assert "PASS" in capsys.readouterr().out


def test_render_labels_scores_as_judgment() -> None:
    text = ps.render([case("U01", 4, 5, 2)])
    assert "Simulated engagement" in text
    assert "not measurements" in text
    assert "| 1 | U01 | case U01 | 4 | 5 | 2 | 80 |" in text


@pytest.mark.parametrize(
    ("heading", "anchor"),
    [
        ("The decision", "the-decision"),
        ("EU AI Act: risk class per use case", "eu-ai-act-risk-class-per-use-case"),
        ("Run the checks (Windows PowerShell, Python 3.12)", "run-the-checks-windows-powershell-python-312"),
        ("`code` and **bold**", "code-and-bold"),
    ],
)
def test_heading_anchors_follow_github(heading: str, anchor: str) -> None:
    assert cl.slug(heading) == anchor


def test_a_link_to_a_missing_file_or_heading_is_reported(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("# Title\n\n## Part one\n\n```\n# not a heading\n```\n", "utf-8")
    page = tmp_path / "b.md"
    page.write_text("[ok](a.md#part-one) [gone](c.md) [bad](a.md#part-two) [self](#here)\n\n## Here\n", "utf-8")
    assert cl.anchors_of(tmp_path / "a.md") == {"title", "part-one"}
    assert cl.check_internal(page, "a.md#part-one", tmp_path) is None
    assert cl.check_internal(page, "#here", tmp_path) is None
    assert cl.check_internal(page, "c.md", tmp_path) == "file not found: c.md"
    assert cl.check_internal(page, "a.md#part-two", tmp_path) == "no heading for #part-two in a.md"


def test_a_link_out_of_the_repository_is_reported(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    (tmp_path / "outside.md").write_text("# Outside\n", "utf-8")
    page = root / "page.md"
    page.write_text("[out](../outside.md)\n", "utf-8")
    assert cl.check_internal(page, "../outside.md", root) == "points outside the repository: ../outside.md"


def test_links_inside_code_fences_and_images_are_not_collected(tmp_path: Path) -> None:
    page = tmp_path / "page.md"
    page.write_text("[one](a.md)\n\n```\n[two](b.md)\n```\n\n![alt](img.png) [three](https://example.org)\n", "utf-8")
    assert cl.links_of(page) == [(1, "a.md"), (7, "https://example.org")]


def test_this_repository_has_no_broken_internal_link(capsys: pytest.CaptureFixture) -> None:
    assert cl.main([]) == 0
    assert "RESULT: PASS" in capsys.readouterr().out
