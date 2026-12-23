import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_album_plan import PlanError, validate_plan, approval_digest


@pytest.mark.parametrize("locale,good,bad", [
    ("zh-CN", "收到啦", "晚"),
    ("zh-TW", "謝謝你", "謝謝謝謝謝"),
    ("en", "Good night!", "a" * 19),
    ("ja", "おやすみ", "Good night"),
    ("ko", "잘 자", "おはよう"),
    ("none", "", "晚安"),
])
def test_caption_modes(locale, good, bad):
    plan = json.loads((ROOT / "templates/album-plan.json").read_text(encoding="utf-8"))
    item = plan["sticker_items"][0]
    plan.update(sticker_items=[item], sticker_count=1, caption_locale=locale,
                captions_enabled=locale != "none")
    item["caption"] = good
    assert validate_plan(plan)["caption_locale"] == locale
    item["caption"] = bad
    with pytest.raises(PlanError):
        validate_plan(plan)


def test_literal_language_change_requires_approval():
    plan = json.loads((ROOT / "templates/album-plan.json").read_text(encoding="utf-8"))
    plan.update(approved=True, approval_note="yes")
    plan["approval_digest"] = approval_digest(plan)
    validate_plan(plan, True)
    plan["caption_locale"] = "zh-TW"
    with pytest.raises(PlanError, match="outdated"):
        validate_plan(plan, True)


def test_preferences(tmp_path):
    def run(project, *args):
        return json.loads(subprocess.check_output(
            [sys.executable, str(ROOT / "scripts/cli.py"), "language",
             "--project-root", str(tmp_path / project), *args], encoding="utf-8"))
    assert run("a", "--message-locale", "ko", "--captions", "ja", "--save")["first_use"]
    result = run("a", "--message-locale", "en")
    assert result["ui_locale"] == "en" and result["caption_locale"] == "ja"
    assert run("a", "--captions", "none")["captions_enabled"] is False
    assert run("a")["caption_locale"] == "ja"
    assert run("b", "--message-locale", "zh-TW")["caption_locale"] == "zh-TW"
    run("a", "--ui", "ko", "--captions", "auto", "--save")
    assert run("a")["caption_locale"] == "ko"
