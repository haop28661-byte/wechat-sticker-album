"""Project-local preferences for the Codex conversation and sticker captions."""
import json
import re
import tempfile
from pathlib import Path


class PlanError(RuntimeError):
    pass


LANGUAGES = ("zh-CN", "zh-TW", "en", "ja", "ko")
CHINESE = (re.compile(r"[\u3400-\u9fff]{2,4}"), "2-4 Chinese characters")
CAPTION_RULES = {
    "zh-CN": CHINESE,
    "zh-TW": CHINESE,
    "en": (re.compile(r"(?=.{1,18}$)[A-Za-z]+(?:[ '’-][A-Za-z]+)*[!?]?"), "1-18 English caption characters"),
    "ja": (re.compile(r"(?=.{1,8}$)[ぁ-ゖァ-ヺ一-鿿々][ぁ-ゖァ-ヺ一-鿿々ー]*[！？!?]?"), "1-8 Japanese caption characters"),
    "ko": (re.compile(r"(?=.{1,8}$)[가-힣]+(?: [가-힣]+)*[！？!?]?"), "1-8 Korean caption characters"),
    "none": (None, "no text"),
}
LABELS = {
    "zh-CN": "交流语言 / 表情配字",
    "zh-TW": "對話語言 / 貼圖文字",
    "en": "Conversation / Sticker captions",
    "ja": "会話言語 / スタンプの文字",
    "ko": "대화 언어 / 스티커 문구",
}


def command_language(args):
    path = Path(args.project_root).expanduser().resolve() / ".wechat-sticker-album/languages.json"
    first = not path.exists()
    try:
        settings = {} if first else json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(settings, dict):
            raise PlanError("Expected an object in languages.json")
        ui = args.ui or settings.get("ui", "auto")
        captions = args.captions or settings.get("captions", "auto")
        if ui not in (*LANGUAGES, "auto") or captions not in (*CAPTION_RULES, "auto"):
            raise PlanError("Invalid language in languages.json")
        if args.save:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
                pending = Path(tmp.name)
            try:
                pending.write_text(json.dumps({"ui": ui, "captions": captions}, indent=2) + "\n",
                                   encoding="utf-8")
                pending.replace(path)
            finally:
                pending.unlink(missing_ok=True)
    except (OSError, ValueError) as exc:
        raise PlanError(f"Cannot read or save {path}: {exc}") from exc
    if ui == "auto":
        ui = args.message_locale
    if captions == "auto":
        captions = ui
    print(json.dumps({"first_use": first, "label": LABELS[ui], "ui_locale": ui,
                      "caption_locale": captions, "captions_enabled": captions != "none",
                      "caption_rule": CAPTION_RULES[captions][1]}, ensure_ascii=False))
    return 0


def register_language(sub):
    parser = sub.add_parser("language", help="Resolve or save project languages.")
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--message-locale", choices=LANGUAGES, default="zh-CN",
                        help="Language of the current user message, identified by Codex.")
    parser.add_argument("--ui", choices=(*LANGUAGES, "auto"))
    parser.add_argument("--captions", choices=(*CAPTION_RULES, "auto"))
    parser.add_argument("--save", action="store_true")
    parser.set_defaults(func=command_language)
