---
name: wechat-sticker-album
description: Produce a complete WeChat sticker album from a character reference image using either native Codex/ChatGPT image generation or a user-configured image API, including a variable-count sticker set, artist cover, chat-list icon, opaque banner, appreciation guide, thank-you reward image, metadata suggestions, preview, QA, transparent-PNG processing, and project-local folder output. Use when a user wants to plan or generate a multi-asset WeChat sticker album; use a general image workflow instead for a single unrelated image.
---

# WeChat Sticker Album

Turn one character reference image into a coherent WeChat sticker album and its supporting assets using native image generation or the provider configured by the current user.

## Language selection before planning

Identify the language of the user's instructions, ignoring quoted captions. For ambiguous short replies keep the conversation language. Map Simplified Chinese, Traditional Chinese, English, Japanese and Korean to `zh-CN`, `zh-TW`, `en`, `ja`, `ko`. Resolve preferences before each new album or language change:

```sh
python "<skill-root>/scripts/cli.py" language --project-root "<project>" --message-locale zh-CN --save
```

Replace the example locale with the detected language. Default `auto` follows the message, and automatic captions follow the UI for a new album. Add `--ui en` for "speak English", `--captions ja` for "Japanese stickers", or `--captions none` for text-free stickers. Save explicit preferences for this project. For one-off requests omit `--save`. Reset either option with `auto`. For a settings-only request report the two choices and stop.

On first use, briefly show 简体中文 · 繁體中文 · English · 日本語 · 한국어 and the no-text option in the resolved language. Continue planning without an extra confirmation. Localize the conversation, instructions, errors, plan, approval request and delivery summary into `ui_locale`. Keep internal theme and style IDs in Chinese. Show both language choices in the plan. Preserve the active album's captions when only the conversation language changes.

Copy the resolved `caption_locale` and `captions_enabled` into each new plan. Write idiomatic, distinct captions in that language, checking simplified versus traditional forms manually. For none, remove every caption field. For a requested caption language change, rewrite all captions and prompts, clear prior approval and present the revised plan. Never translate captions while generating. Check the rendered text against the approved strings, including punctuation. Metadata and supporting copy have separate requirements.

## Deliverables

Produce the requested sticker count plus, unless explicitly omitted:

- one artist cover
- one chat-list icon
- one opaque display banner
- one appreciation guide when appreciation is in scope
- one thank-you reward image when appreciation is in scope
- one preview image
- one complete project-local output folder
- metadata suggestions for name, introduction, style, and theme

Read [references/production-spec.md](references/production-spec.md) before planning counts, metadata, QA, retries, or delivery.

Read [references/prompt-recipes.md](references/prompt-recipes.md) before writing prompts.

Read [references/provider-config.md](references/provider-config.md) before configuring or diagnosing an image API.

Read [references/backend-selection.md](references/backend-selection.md) before choosing between native image generation and an HTTP image provider.

Read [references/plan-first.md](references/plan-first.md) before the first image-generation call.

## Runtime dependencies

- Use Python 3.10 or newer.
- Install `requirements.txt`.
- Use `scripts/cli.py` for provider checks, generation, finalization, and installation.
- Use `vendor/meme-sticker/scripts/sticker_sheet_lib.py` only through the bundled finalizer.
- Read the vendored style reference at `vendor/gpt-image-2-style-library/references/style-library.md` when a visual style template is needed.

Never print, store in generated metadata, or commit an API key.

## Workflow

### 1. Select the generation backend

Apply this order:

1. Follow an explicit user choice or project instruction.
2. Use native Codex/ChatGPT image generation when the current session exposes it and no project policy requires an HTTP provider.
3. Otherwise use the configured OpenAI-compatible or custom HTTP provider.
4. Ask about API configuration only when native generation is unavailable and no valid API provider exists.

With native generation, do not run `doctor`, request an API key, or show API setup instructions. Generate directly with the host image tool and save the resulting source images into the album's project-local `source` folder.

With an HTTP provider, run:

```powershell
python "<skill-root>\scripts\cli.py" doctor
```

Use `--probe` only when the configured provider exposes a compatible `GET /models` endpoint.

Completion: one provisional backend is selected for presentation in the album plan. Native mode requires no API configuration; HTTP mode requires a valid profile and credential source.

### 2. Establish the album contract

Inspect the reference image and identify the non-negotiable identity anchors: face, silhouette, ears, hair or wool, horns, markings, clothing, accessories, palette, and line treatment.

Collect or infer:

- sticker count and theme
- captions or no-caption mode
- 1 or 2 approved visual styles
- required supporting assets
- name and introduction rules
- project-local output folder name

Completion: every required asset, count, theme, style, and character anchor is explicit.

### 3. Plan before generation

Create `plan.json` from `templates/album-plan.json` under:

```text
<project>/.wechat-sticker-album/work/<run>/plan.json
```

Include:

- backend and profile/model, or native generation
- exact sticker count
- theme and 1 or 2 styles
- every caption and action
- theme-related status for each sticker
- supporting assets

Run the non-approved validation:

```powershell
python "<skill-root>\scripts\cli.py" validate-plan `
  --plan-file "<plan.json>"
```

Present the complete plan in the conversation and stop. A request to create a sticker album is not approval to start paid generation.

Only after an explicit phrase such as “确认开始”, “按这个生成”, or “直接生成，不用确认”:

Record consent with `python "<skill-root>/scripts/cli.py" approve-plan --plan-file "<plan.json>" --note "<confirmation>"`. Re-run validation with `--require-approved` before generating. For revisions reset `approved` to false, clear `approval_note` and remove `approval_digest` before presenting the new draft.

If the user changes the backend, count, theme, styles, captions, or supporting assets, present the revised plan and request approval again.

Completion: the approved plan passes `validate-plan --require-approved`; no image has been generated before this point.

### 4. Generate sticker batches

For `N` stickers:

- generate `floor(N / 6)` sheets, each exactly 3 columns by 2 rows
- generate the remaining `N % 6` stickers singly

Use the configured profile and preferred model for the HTTP backend:

```powershell
python "<skill-root>\scripts\cli.py" generate `
  --plan-file "<plan.json>" `
  --profile "<profile>" `
  --reference "<reference.png>" `
  --prompt-file "<sheet-prompt.txt>" `
  --size "<sheet-size-from-profile>" `
  --output "<project>/.wechat-sticker-album/work/<run>/source/sheet-01.png"
```

If the profile supports reference-image editing, use it. If it is text-only, use `--text-only` only after warning that identity consistency will be weaker.

When native generation is selected, use the current Codex/ChatGPT image tool directly with the same prompt contracts. Do not invoke the HTTP generation CLI. Save each generated source under:

```text
<project>/.wechat-sticker-album/work/<run>/source/
```

Before approval, list any proposed fallback profiles in `backend.fallback_profiles` and show them to the user. Only approved names among the first two configured fallbacks may be retried. Inspect each sheet before generating the next.

Completion: character identity, cell boundaries, captions, and absence of unintended text pass visual inspection.

### 5. Generate supporting assets

Use the prompt recipes for:

- artist cover: recognizable half/full body, transparent, no white die-cut outline
- chat-list icon: complete frontal head, transparent, no square frame
- banner: opaque, story-driven, no text
- appreciation guide: opaque 75:56 with text-free and text versions
- thank-you image: opaque 1:1 with text-free and text versions

Generate text-free bases for appreciation assets. Use a local font and the approved Chinese copy to create text versions.

Completion: each source image passes character, composition, relevant-content, opacity, and aspect-ratio checks.

### 6. Finalize into the project

Write output below the current project:

```text
<project>/outputs/wechat-sticker-album/<timestamp>-sticker-album/
```

Keep plans and source images in the hidden working directory; the visible output folder remains clean.

Run the finalizer:

```powershell
python "<skill-root>\scripts\finalize_album.py" `
  --sheet "<sheet-01.png>" --sheet "<sheet-02.png>" `
  --single "<single-01.png>" `
  --cover-source "<cover-source.png>" `
  --chat-icon-source "<chat-icon-source.png>" `
  --banner-source "<banner-source.png>" `
  --appreciation-source "<appreciation-clean.png>" `
  --appreciation-text-source "<appreciation-text.png>" `
  --thank-you-source "<thank-you-clean.png>" `
  --thank-you-text-source "<thank-you-text.png>" `
  --output-dir "<project>/outputs/wechat-sticker-album/<run>" `
  --expected-count "<N>" `
  --metadata-json "<metadata.json>"
```

The finalizer creates the complete folder by default. Add `--zip` only when the user asks for an archive.

Completion: the command exits successfully, every expected asset appears, and `manifest.json` matches the folder.

### 7. Deliver

Present the preview first, then the output folder path and optional ZIP. Report verified counts, dimensions, opacity/transparency, file-size limits, provider profile, and unresolved warnings.

Do not present failed source images, temporary extraction output, API credentials, or debug traces unless the user asks for them.
