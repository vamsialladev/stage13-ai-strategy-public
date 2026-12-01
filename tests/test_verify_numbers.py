"""Tests for tools/verify_numbers.py: the check must fail when it should."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import verify_numbers as vn

ENTRIES = {
    "C01": {
        "id": "C01",
        "stage": 9,
        "kind": "measured-live",
        "source": "stage/results.md",
        "quotes": ["cost fell by 26.0% to $0.001275 a case, at 78 of 80"],
        "values": ["26.0%", "$0.001275", "78 of 80"],
        "claim": "x",
    },
    "C02": {
        "id": "C02",
        "stage": 9,
        "kind": "decision",
        "source": "stage/memo.md",
        "quotes": ["we stop"],
        "values": [],
    },
}


def run_line(line: str, model_text: str = "") -> list[str]:
    report = vn.Report()
    vn.check_line(line, "doc.md:1", ENTRIES, model_text, report)
    return report.errors


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("It cost $1,591.40 a month.", ["$1,591.40"]),
        ("Down 26.0%, from $0.001723.", ["26.0%", "$0.001723"]),
        ("Right in 78 of 80 cases (87/90 on injection).", ["78 of 80", "87/90"]),
        ("Between 12× and 1,407× the API.", ["12×", "1,407×"]),
        ("A median of 9.89 s and 1,555 ms at p95.", ["9.89 s", "1,555 ms"]),
        ("A 30/60/90 plan, 24/7 cover, in 2026-11-29, for 320 cases.", ["24/7"]),
        ("Three runs, version 1.2.0, top 5.", []),
        ("It cost $500, and then $5.65.", ["$500", "$5.65"]),
    ],
)
def test_tokens_are_numbers_with_a_unit(line: str, expected: list[str]) -> None:
    assert vn.tokens_in(line) == expected


def test_a_number_without_a_tag_fails() -> None:
    errors = run_line("The saving was 26.0%.")
    assert errors == ["doc.md:1: number without a source or label: 26.0%"]


def test_a_cited_number_from_the_entry_passes() -> None:
    assert run_line("The saving was 26.0% at 78 of 80. {C01}") == []


def test_a_cited_line_with_a_number_from_elsewhere_fails() -> None:
    errors = run_line("The saving was 27.0%, or 26.0%. {C01}")
    assert errors == ["doc.md:1: 27.0% is not a value of C01"]


def test_a_citation_with_none_of_its_numbers_on_the_line_fails() -> None:
    errors = run_line("Caching was cheaper. {C01}")
    assert errors == ["doc.md:1: {C01} is cited but none of its numbers is on the line"]


def test_a_citation_without_values_needs_no_number() -> None:
    assert run_line("We stop self-hosting. {C02}") == []


def test_an_unknown_citation_fails() -> None:
    assert "doc.md:1: unknown citation {C99}" in run_line("Something. {C99}")


@pytest.mark.parametrize("tag", ["{P}", "{A}", "{T}"])
def test_a_label_lets_an_uncited_number_through(tag: str) -> None:
    assert run_line(f"We assume $220,000 a year. {tag}") == []


def test_a_label_does_not_excuse_a_citation_with_no_number() -> None:
    errors = run_line("We project $8.43 a month. {C01} {P}")
    assert errors == ["doc.md:1: {C01} is cited but none of its numbers is on the line"]


def test_a_model_figure_must_be_in_the_cost_model_output() -> None:
    assert run_line("Year one is $1,008,098. {M}", model_text="| $1,008,098 |") == []
    errors = run_line("Year one is $1,000,000. {M}", model_text="| $1,008,098 |")
    assert errors == ["doc.md:1: $1,000,000 is tagged {M} but is not in the cost model output"]


def test_allowed_tokens_need_no_tag() -> None:
    assert run_line("Spend so far: $0. Regulation (EU) 2024/1689. Cover is 24/7.") == []


def test_values_must_sit_inside_their_quotes() -> None:
    bad = {"C01": {**ENTRIES["C01"], "values": ["30.4%"], "numeric": {"cost": "0.5"}}}
    report = vn.Report()
    vn.check_registry_shape(bad, report)
    assert report.errors == [
        "C01: value '30.4%' is not inside its quotes",
        "C01: numeric cost=0.5 is not inside its quotes",
    ]


def test_quotes_are_checked_against_the_source_file_ignoring_line_breaks(tmp_path: Path) -> None:
    (tmp_path / "stage").mkdir()
    (tmp_path / "stage" / "results.md").write_text("cost fell by 26.0% to $0.001275 a\ncase, at 78 of 80\n", "utf-8")
    report = vn.Report()
    vn.check_sources({"C01": ENTRIES["C01"]}, tmp_path, report)
    assert report.errors == []
    assert report.counts["quotes"] == 1


def test_a_changed_source_fails_the_quote_check(tmp_path: Path) -> None:
    (tmp_path / "stage").mkdir()
    (tmp_path / "stage" / "results.md").write_text("cost fell by 25.0% to $0.001275 a case, at 78 of 80", "utf-8")
    report = vn.Report()
    vn.check_sources({"C01": ENTRIES["C01"]}, tmp_path, report)
    assert len(report.errors) == 1
    assert "quote not found in stage/results.md" in report.errors[0]


def test_a_missing_source_file_fails(tmp_path: Path) -> None:
    report = vn.Report()
    vn.check_sources({"C01": ENTRIES["C01"]}, tmp_path, report)
    assert report.errors == ["C01: source file missing: stage/results.md"]


def make_repo(tmp_path: Path, body: str, banner: str = "> Simulated engagement.") -> Path:
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "01-memo.md").write_text(f"# Memo\n\n{banner}\n\n{body}\n", "utf-8")
    return tmp_path


def test_documents_must_say_they_are_simulated(tmp_path: Path) -> None:
    root = make_repo(tmp_path, "Plain text.", banner="> A real engagement.")
    report = vn.Report()
    vn.check_documents(ENTRIES, report, root)
    assert "docs/01-memo.md: does not say it is simulated in its first 8 lines" in report.errors


def test_placeholders_fail(tmp_path: Path) -> None:
    root = make_repo(tmp_path, "Owner: TBD.")
    report = vn.Report()
    vn.check_documents(ENTRIES, report, root)
    assert "docs/01-memo.md:5: placeholder text" in report.errors


def test_code_fences_are_not_read_and_unused_citations_are_listed(tmp_path: Path) -> None:
    root = make_repo(tmp_path, '```json\n{"share": "50%"}\n```\n\nDown 26.0%. {C01}')
    report = vn.Report()
    vn.check_documents(ENTRIES, report, root)
    assert report.errors == []
    assert report.warnings == ["citations never used in a document: C02"]
    assert report.counts["citations_used"] == 1


def test_no_documents_is_an_error(tmp_path: Path) -> None:
    report = vn.Report()
    vn.check_documents(ENTRIES, report, tmp_path)
    assert report.errors == ["no documents found to check"]


def entry(source: str, quote: str = "an aggregate result: 78/80") -> dict:
    return {"id": "C99", "stage": 11, "kind": "measured-live", "source": source, "quotes": [quote], "values": [], "claim": "x"}


@pytest.mark.parametrize(
    "source",
    [
        "stage11-public-release/eval/sealed/heldout.jsonl",
        "stage12-public-release/sealed/heldout_cases.jsonl",
        "stage11-public-release/results/live/live-a-heldout-r1/results.jsonl",
        "stage11-public-release/results/live/live-b-held-out-r2/summary.md",
        "loyalty-support-modernization/evaluations/labels/review.md",
        "stage12-public-release/gate/expected-answers.md",
    ],
)
def test_a_quote_from_a_sealed_or_held_out_path_fails(source: str) -> None:
    report = vn.Report()
    vn.check_publishable({"C99": entry(source)}, report)
    assert report.errors == [f"C99: source is a sealed or held-out path: {source}"]


@pytest.mark.parametrize(
    ("quote", "kind"),
    [
        ("HO-999 was a false routine", "a sealed held-out or stress case ID"),
        ('{"expected_outcome": "adjust"}', "a label field"),
        ("read from eval/sealed", "a sealed path"),
        ("seed 12345678", "a seed literal"),
        ("key sk-ant-api03-xyz", "a secret shape"),
    ],
)
def test_a_quote_holding_sealed_content_or_a_secret_fails(quote: str, kind: str) -> None:
    report = vn.Report()
    vn.check_publishable({"C99": entry("stage11-public-release/docs/report.md", quote)}, report)
    assert report.errors == [f"C99: a quote contains {kind}"]


@pytest.mark.parametrize(
    ("private", "public"),
    [("stage11-draft-serving", "stage11-public-release"), ("stage12-ai-platform", "stage12-public-release")],
)
def test_a_private_repository_with_a_public_snapshot_must_not_be_cited(private: str, public: str) -> None:
    report = vn.Report()
    vn.check_publishable({"C99": entry(f"{private}/docs/spend.md")}, report)
    assert report.errors == [f"C99: cite the public snapshot {public}/, not {private}/docs/spend.md"]


def test_aggregate_quotes_from_documents_pass_and_the_register_says_where_each_is_published() -> None:
    entries = {
        "C01": entry("stage11-public-release/docs/m5-arm-b-report.md", "| Drafts | 228 of 240 | 230 of 240 |"),
        "C02": entry("a-private-stage/docs/session-handoff.md", "neither model meets the marks"),
    }
    report = vn.Report()
    vn.check_publishable(entries, report)
    assert report.errors == []
    register = vn.render_register(entries, {})
    assert "`vamsialladev/stage11-draft-serving-public`" in register
    assert "| private |" in register


def test_every_real_citation_is_publishable() -> None:
    report = vn.Report()
    vn.check_publishable(vn.load_registry(), report)
    assert report.errors == []


def test_a_duplicate_citation_id_is_refused(tmp_path: Path) -> None:
    path = tmp_path / "citations.json"
    path.write_text(json.dumps({"citations": [ENTRIES["C02"], ENTRIES["C02"]]}), "utf-8")
    with pytest.raises(ValueError, match="duplicate citation id C02"):
        vn.load_registry(path)


def test_the_run_is_not_run_when_no_source_folder_exists(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    assert vn.main(["--sources", str(tmp_path)]) == 3
    assert "NOT RUN" in capsys.readouterr().out


def test_this_repository_passes_against_its_registry(capsys: pytest.CaptureFixture) -> None:
    """The documents agree with the registry. Sources are not read here: CI does not have them."""
    assert vn.main(["--registry-only"]) == 0
    out = capsys.readouterr().out
    assert "Sources: NOT RUN (--registry-only)" in out
    assert "RESULT: PASS" in out


def test_this_repository_passes_against_the_source_files_when_they_are_present(capsys: pytest.CaptureFixture) -> None:
    sources = vn.ROOT.parent
    if not (sources / "stage12-public-release" / "README.md").is_file():
        pytest.skip("the earlier stages are not beside this repository (expected in CI)")
    assert vn.main(["--sources", str(sources)]) == 0
    assert "RESULT: PASS" in capsys.readouterr().out


def test_every_document_the_stage_promises_exists() -> None:
    names = sorted(p.name[:2] for p in (vn.ROOT / "docs").glob("[0-9][0-9]-*.md"))
    assert names == [f"{n:02d}" for n in range(1, 15)]
