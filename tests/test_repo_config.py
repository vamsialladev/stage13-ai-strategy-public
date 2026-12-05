"""Repository configuration that the public refresh carries over: Dependabot covers the CI actions and pip, weekly.

This file is published, so it must not use anything the export leaves out; the private export tests check that the
export keeps the config."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_dependabot_updates_actions_and_pip_weekly():
    text = (ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
    assert text.splitlines()[0].startswith("#") and "version: 2" in text
    blocks = text.split("- package-ecosystem: ")[1:]
    ecosystems = {block.split("\n", 1)[0].strip().strip('"'): block for block in blocks}
    assert set(ecosystems) == {"github-actions", "pip"}
    for block in ecosystems.values():
        assert 'directory: "/"' in block and 'interval: "weekly"' in block
        assert "open-pull-requests-limit: 3" in block
        assert "groups:" in block and 'update-types: ["minor", "patch"]' in block
