"""scripts/check.ps1 stops at the first failing step, and the pre-push hook refuses a push when it fails.

The script runs for real under PowerShell (Windows PowerShell or pwsh), with a fake "python" that records each
command and fails the one named in FAIL. Skipped where no PowerShell is installed.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PS = shutil.which("powershell") or shutil.which("pwsh")
pytestmark = pytest.mark.skipif(PS is None, reason="PowerShell is not installed")

FAKE = """import os, sys
cmd = " ".join(sys.argv[1:])
with open(os.environ["CHECK_LOG"], "a", encoding="utf-8") as f:
    f.write(cmd + "\\n")
sys.exit(1 if os.environ.get("CHECK_FAIL") and os.environ["CHECK_FAIL"] in cmd else 0)
"""


def run_check(tmp_path: Path, fail: str) -> tuple[subprocess.CompletedProcess, list[str]]:
    (tmp_path / "scripts").mkdir()
    shutil.copyfile(ROOT / "scripts" / "check.ps1", tmp_path / "scripts" / "check.ps1")
    (tmp_path / "fake.py").write_text(FAKE, encoding="utf-8")
    if os.name == "nt":
        fake = tmp_path / "python.cmd"
        fake.write_text(f'@"{sys.executable}" "{tmp_path / "fake.py"}" %*\r\n', encoding="utf-8")
    else:
        fake = tmp_path / "python"
        fake.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{tmp_path / "fake.py"}" "$@"\n', encoding="utf-8")
        fake.chmod(0o755)
    log = tmp_path / "log.txt"
    env = {**os.environ, "CHECK_PYTHON": str(fake), "CHECK_LOG": str(log), "CHECK_FAIL": fail}
    result = subprocess.run(
        [PS, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(tmp_path / "scripts" / "check.ps1"), "-NoMarkdown"],
        capture_output=True,
        text=True,
        env=env,
        timeout=600,  # 120 s timed out once while the laptop was loaded (verification log row 65); a real run takes seconds
    )
    calls = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    return result, calls


def test_every_step_runs_when_all_pass(tmp_path):
    result, calls = run_check(tmp_path, fail="")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "ALL CHECKS PASSED" in result.stdout
    assert len(calls) == 8
    assert calls[-1] == "tools/verify_numbers.py"


@pytest.mark.parametrize(
    ("fail", "steps_run"),
    [("ruff check", 1), ("-m pytest", 3), ("-m explorer.audit", 6), ("tools/check_links.py", 7)],
)
def test_it_stops_at_the_first_failure(tmp_path, fail, steps_run):
    result, calls = run_check(tmp_path, fail=fail)
    assert result.returncode == 1
    assert "Stopped here; later checks did not run." in result.stdout
    assert "ALL CHECKS PASSED" not in result.stdout
    assert len(calls) == steps_run, calls
    assert fail in calls[-1]


def test_the_pre_push_hook_runs_the_check_and_refuses_on_failure():
    hook = (ROOT / ".githooks" / "pre-push").read_text(encoding="utf-8")
    assert "scripts/check.ps1" in hook
    assert hook.count("exit 1") >= 2  # no PowerShell, or a failed check: the push is refused
    assert "\r\n" not in hook  # Git runs it with sh, which rejects CRLF line endings
