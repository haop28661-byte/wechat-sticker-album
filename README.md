# WeChat Sticker Album

**English** · [简体中文](docs/i18n/README.zh-CN.md) · [繁體中文](docs/i18n/README.zh-TW.md) · [日本語](docs/i18n/README.ja.md) · [한국어](docs/i18n/README.ko.md)

**One character, 24 ways to reply. What would your group chat say?**

Attach a drawing or a photo of your pet. This Codex skill plans the reactions, then helps make transparent stickers, a cover, a chat icon and a banner. You see every pose and caption before generation.

![WeChat Sticker Album](docs/assets/social-preview.png)

[![CI](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml/badge.svg)](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml)
[![MIT](https://img.shields.io/badge/license-MIT-08765b)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-32638c)
[![Version](https://img.shields.io/badge/version-2.3.0-435469)](CHANGELOG.md)

## 💬 What do I send in Codex?

After installation, attach one clear picture you have permission to use. Paste this into the chat, including the $ sign.

```text
$wechat-sticker-album
Use the attached character to plan 24 cute WeChat stickers for group chats. Keep the markings and colors. Use unique Chinese captions of 2–4 characters. Show each pose, caption and image provider first. Wait for my approval before generating anything.
```

**Want a change?**

> Make sticker 14 a sleepy wave with the caption “晚安”. Show me the revised plan first.

**Happy with the plan?**

> I approve this plan. Generate the album and include a ZIP.

![24 stickers from a finished WeChat album](docs/assets/example.png)

*24 stickers from a finished WeChat album*

[Open the full album preview](docs/assets/preview.jpg) · [Banner](docs/assets/banner.png)

## 📦 First-time setup

Use Python 3.10+ and Codex with skill support. Download Code → Download ZIP, extract it, then open a terminal in the folder containing install.ps1. Run the commands for your system to install for your account. Open a new Codex chat afterward.

**Windows · PowerShell**

```powershell
python -m pip install -r requirements.txt
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Scope Global
```

**macOS / Linux**

```sh
python3 -m pip install -r requirements.txt
sh install.sh --scope global
```

## 🖼️ Where do my stickers go?

`outputs/wechat-sticker-album/<run>/`

Open preview.jpg first. Check the lettering, character details and transparent edges before uploading. Ask for a specific sticker number to be redone if needed.

## Can I skip the captions?

Ask for “No text on the stickers”. You can also say “Speak English and use Japanese captions.” Conversation and captions each support Simplified Chinese, Traditional Chinese, English, Japanese and Korean. Codex follows your message by default. Choices are saved per project. Say “this time only” for a temporary change.

## Do I need an API key?

Native image generation needs no separate key. An external provider may charge for each request. Confirm the provider before you approve. Never paste keys into chat.

## Advanced guides in English

[Installation](docs/installation.md) · [API](docs/providers.md) · [CLI](docs/usage.md) · [Troubleshooting](docs/troubleshooting.md) · [Development](docs/development.md)

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
