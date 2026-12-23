# Usage

## Project languages

Codex identifies the language of the request. To speak Chinese and make Japanese stickers, say “用中文交流，做日语表情”. To persist this manually from the project directory:

```sh
python scripts/cli.py language --message-locale zh-CN --ui zh-CN --captions ja --save
python scripts/cli.py language --message-locale en --ui auto --captions auto --save
```

The second command resets both choices. Omit `--save` to preview. Settings live in `.wechat-sticker-album/languages.json`. Copy the resolved caption fields into the draft before approval. Existing approved plans stay unchanged.

| caption_locale | Project layout limit | Example |
|---|---|---|
| zh-CN | 2–4 Han characters | 收到啦 |
| zh-TW | 2–4 Han characters | 謝謝你 |
| en | 1–18 characters | Good night! |
| ja | 1–8 characters | おやすみ |
| ko | 1–8 characters | 잘 자 |
| none | Set captions_enabled to false and omit captions | — |

Spaces and punctuation count. These are layout defaults. Check meaning, Chinese variants and rendered text visually. CLI flags and raw diagnostics remain in English. Album metadata rules are unchanged.

## 1. Initialize

This step is only for the HTTP backend. If the current Codex session has native image generation, skip API initialization and continue with planning.

```powershell
python scripts/cli.py init --scope project --project-root .
```

Edit `.wechat-sticker-album/config.json`, then:

```powershell
python scripts/cli.py doctor
```

## 2. Plan

Create an album plan from `templates/album-plan.json`:

```powershell
python scripts/cli.py validate-plan --plan-file path/to/plan.json
```

The skill presents the backend, count, theme, styles, every sticker, supporting assets, and output path. No image generation should happen until the user explicitly approves the plan.

After the user explicitly confirms the displayed plan, record the confirmation below. Replace the sample note with their words. Old plans without an approval digest need fresh confirmation. To revise a plan, set `approved` to false, clear `approval_note`, remove `approval_digest` and present it again. The digest catches changed plan fields. It cannot verify consent, prompt files or changes to a provider's configuration.

For HTTP generation set `backend.mode` to `api` and `backend.profile` to the chosen profile before review. Include optional `backend.fallback_profiles` by name in the review. By default only the chosen profile is used.

```powershell
python scripts/cli.py approve-plan --plan-file path/to/plan.json --note "Yes, use this plan"
```

Check the saved approval:

```powershell
python scripts/cli.py validate-plan `
  --plan-file path/to/plan.json `
  --require-approved
```

## 3. Generate source assets

### Native Codex/ChatGPT backend

Ask Codex to generate each planned sheet or asset directly. The skill saves results under:

```text
<project>/.wechat-sticker-album/work/<run>/source/
```

It does not request an API key.

### HTTP backend

Example:

```powershell
python scripts/cli.py generate `
  --plan-file path/to/plan.json `
  --reference character.png `
  --prompt-file prompts/sheet-01.txt `
  --size 1536x1024 `
  --output .wechat-sticker-album/work/run/source/sheet-01.png
```

The CLI chooses reference editing when the selected profile supports it. Use `--text-only` only when working without reference-image support.

## 4. Finalize

```powershell
python scripts/finalize_album.py `
  --sheet .wechat-sticker-album/work/run/source/sheet-01.png `
  --cover-source .wechat-sticker-album/work/run/source/cover.png `
  --chat-icon-source .wechat-sticker-album/work/run/source/icon.png `
  --banner-source .wechat-sticker-album/work/run/source/banner.png `
  --appreciation-source .wechat-sticker-album/work/run/source/appreciation-clean.png `
  --appreciation-text-source .wechat-sticker-album/work/run/source/appreciation-text.png `
  --thank-you-source .wechat-sticker-album/work/run/source/thank-you-clean.png `
  --thank-you-text-source .wechat-sticker-album/work/run/source/thank-you-text.png `
  --output-dir outputs/wechat-sticker-album/run `
  --expected-count 6
```

Output is a complete folder by default. Add:

```powershell
--zip
```

when an archive is also required.

## 5. Check delivery

Open `preview.jpg`, then verify:

- expected sticker count
- character identity
- caption uniqueness and theme alignment
- transparent sticker and icon edges
- supporting asset dimensions and file sizes
- `manifest.json`
