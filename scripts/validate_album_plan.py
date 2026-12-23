#!/usr/bin/env python3
"""Validate an album plan before image generation starts."""

from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
import math
import sys
from pathlib import Path

from album_spec import STYLE_OPTIONS, THEME_OPTIONS


from album_languages import CAPTION_RULES, PlanError


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8")


def _require_bool(container: dict, key: str, label: str) -> bool:
    value = container.get(key)
    if not isinstance(value, bool):
        raise PlanError(f"{label}.{key} must be true or false")
    return value


def approval_digest(plan: dict) -> str:
    fields = {k: v for k, v in plan.items() if k != "approval_digest"}
    data = json.dumps(fields, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def record_approval(path_value: str, note: str) -> None:
    path = Path(path_value).expanduser().resolve()
    plan = read_plan(path)
    if not isinstance(plan, dict):
        raise PlanError("Plan root must be a JSON object")
    plan.update(approved=True, approval_note=note)
    plan["approval_digest"] = approval_digest(plan)
    validate_plan(plan, require_approved=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        pending = Path(tmp.name)
    try:
        pending.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)


def validate_plan(plan: dict, require_approved: bool = False) -> dict:
    if not isinstance(plan, dict):
        raise PlanError("Plan root must be a JSON object")
    if plan.get("version") != 1:
        raise PlanError("Plan version must be 1")

    album_name = plan.get("album_name")
    if not isinstance(album_name, str) or not album_name.strip():
        raise PlanError("album_name must be a non-empty string")
    theme = plan.get("theme")
    if theme not in THEME_OPTIONS:
        raise PlanError("theme must be an approved theme value")
    styles = plan.get("styles")
    if (
        not isinstance(styles, list)
        or not 1 <= len(styles) <= 2
        or any(style not in STYLE_OPTIONS for style in styles)
    ):
        raise PlanError("styles must contain 1 or 2 approved style values")

    count = plan.get("sticker_count")
    if not isinstance(count, int) or count <= 0:
        raise PlanError("sticker_count must be a positive integer")
    items = plan.get("sticker_items")
    if not isinstance(items, list) or len(items) != count:
        raise PlanError("sticker_items length must equal sticker_count")

    captions_enabled = plan.get("captions_enabled")
    if not isinstance(captions_enabled, bool):
        raise PlanError("captions_enabled must be true or false")
    caption_locale = plan.get("caption_locale", "zh-CN" if captions_enabled else "none")
    if not isinstance(caption_locale, str) or caption_locale not in CAPTION_RULES:
        raise PlanError("Unsupported caption_locale")
    if captions_enabled != (caption_locale != "none"):
        raise PlanError("captions_enabled and caption_locale disagree")
    caption_pattern, caption_rule = CAPTION_RULES[caption_locale]
    captions = []
    theme_related = 0
    for expected_index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise PlanError(f"sticker_items[{expected_index - 1}] must be an object")
        if item.get("index") != expected_index:
            raise PlanError(f"sticker_items[{expected_index - 1}].index must be {expected_index}")
        action = item.get("action")
        if not isinstance(action, str) or not action.strip():
            raise PlanError(f"sticker {expected_index}: action is required")
        related = item.get("theme_related")
        if not isinstance(related, bool):
            raise PlanError(f"sticker {expected_index}: theme_related must be true or false")
        if related:
            theme_related += 1
        caption = item.get("caption")
        if captions_enabled:
            if not isinstance(caption, str) or not caption_pattern.fullmatch(caption):
                raise PlanError(
                    f"sticker {expected_index}: caption must contain {caption_rule}"
                )
            captions.append(caption.casefold().replace("’", "'"))
        elif caption not in (None, ""):
            raise PlanError(f"sticker {expected_index}: remove caption in no-text mode")
    if captions and len(set(captions)) != len(captions):
        raise PlanError("captions must be unique")
    minimum_related = math.ceil(count / 2)
    if theme_related < minimum_related:
        raise PlanError(
            f"at least {minimum_related} stickers must be theme-related; got {theme_related}"
        )

    backend = plan.get("backend")
    if not isinstance(backend, dict) or backend.get("mode") not in {"native", "api"}:
        raise PlanError("backend.mode must be native or api")
    if backend["mode"] == "api":
        profile = backend.get("profile")
        if not isinstance(profile, str) or not profile.strip():
            raise PlanError("API backend requires a non-empty profile")
        fallbacks = backend.get("fallback_profiles", [])
        if not isinstance(fallbacks, list) or not all(isinstance(p, str) and p.strip() for p in fallbacks):
            raise PlanError("backend.fallback_profiles must be a list of profile names")
    reason = backend.get("reason")
    if not isinstance(reason, str) or not reason.strip():
        raise PlanError("backend.reason is required")

    assets = plan.get("supporting_assets")
    if not isinstance(assets, dict):
        raise PlanError("supporting_assets must be an object")
    for key in (
        "artist_cover",
        "chat_icon",
        "banner",
        "appreciation_guide",
        "thank_you_image",
    ):
        _require_bool(assets, key, "supporting_assets")

    approved = plan.get("approved")
    if not isinstance(approved, bool):
        raise PlanError("approved must be true or false")
    approval_note = plan.get("approval_note")
    if not isinstance(approval_note, str):
        raise PlanError("approval_note must be a string")
    if approved and not approval_note.strip():
        raise PlanError("approval_note is required when approved is true")
    if require_approved and not approved:
        raise PlanError("Plan is not approved; stop before image generation")

    if approved and plan.get("approval_digest") != approval_digest(plan):
        raise PlanError("Missing or outdated approval. Review the plan and run approve-plan again.")

    return {
        "ok": True,
        "album_name": album_name,
        "sticker_count": count,
        "theme": theme,
        "styles": styles,
        "caption_locale": caption_locale,
        "backend": backend,
        "theme_related": theme_related,
        "minimum_theme_related": minimum_related,
        "approved": approved,
        "supporting_assets": assets,
    }


def read_plan(path_value: str | Path) -> dict:
    path = Path(path_value).expanduser().resolve()
    if not path.is_file():
        raise PlanError(f"Plan file does not exist: {path}")
    try:
        plan = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise PlanError(f"Plan file is not valid JSON: {path}") from exc
    return plan


def load_and_validate(path_value: str | Path, require_approved: bool = False) -> dict:
    plan = read_plan(path_value)
    result = validate_plan(plan, require_approved=require_approved)
    result["plan_file"] = str(Path(path_value).expanduser().resolve())
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate an album plan before generation.")
    parser.add_argument("plan_file")
    parser.add_argument("--require-approved", action="store_true")
    return parser.parse_args()


def main() -> int:
    _configure_stdio()
    args = parse_args()
    print(
        json.dumps(
            load_and_validate(args.plan_file, require_approved=args.require_approved),
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except PlanError as exc:
        print(f"Plan validation failed: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc
