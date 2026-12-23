# WeChat Sticker Album

[English](../../README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

**一张角色图，24 种群聊神回复。从「收到」到「先溜了」，让你的角色替你说。**

把宠物照片或角色画稿发给 Codex，这个 Skill 会先帮你设计整套表情的动作和配字。你点头后再出图，还能一起制作透明表情、专辑封面、聊天图标和横幅。

![WeChat Sticker Album](../assets/social-preview.png)

[![CI](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml/badge.svg)](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml)
[![MIT](https://img.shields.io/badge/license-MIT-08765b)](../../LICENSE)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-32638c)
[![Version](https://img.shields.io/badge/version-2.3.0-435469)](../../CHANGELOG.md)

## 💬 第一次用，给 Codex 发什么？

安装后，在对话框上传一张清晰、有权使用的角色图，再复制下面这段话发送。开头的 $ 也要保留。

```text
$wechat-sticker-album
用我上传的角色做一套 24 张微信表情，主题是群聊必备，风格软萌可爱。保留角色的花纹和配色，每张配一句 2～4 个汉字的短语，内容不要重复。先列出每张的动作和配字，告诉我用什么方式出图，等我确认再生成。
```

**想改其中一张？**

> 第 14 张改成困得睁不开眼，挥手说「晚安」。先给我看修改后的方案。

**看完方案，满意了怎么说？**

> 确认按这版方案开始生成，完成后再给我一份 ZIP 压缩包。

![真实成品展示 · 24 张微信表情](../assets/example.png)

*真实成品展示 · 24 张微信表情*

[查看完整专辑，含封面、横幅和赞赏素材](../assets/preview.jpg) · [Banner](../assets/banner.png)

## 📦 还没安装？

准备好 Python 3.10 或更高版本和支持 Skill 的 Codex。在仓库首页点击 Code → Download ZIP，解压后在有 install.ps1 的文件夹打开终端。按你的系统运行下方命令，即可为当前用户安装。然后新开一个 Codex 对话。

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

## 🖼️ 做好后去哪里找？

`outputs/wechat-sticker-album/<run>/`

先打开 preview.jpg 看整套效果。检查文字、角色特征和透明边缘，满意后再上传。哪张不合适，直接告诉 Codex 重做第几张。

## 可以不要文字吗？

可以，直接说「表情不要文字」。也可以说「用简体中文和我交流，表情配日语」。交流和配字都支持简体中文、繁体中文、英语、日语、韩语。默认跟随你的消息，指定的偏好按项目保存。加上「仅这次」就不会改变默认值。

## 需要 API 密钥吗？

有内置生图能力时无需另配密钥。外部服务可能按次收费，确认方案前请看清使用的服务。不要把密钥发到对话里。

## 进阶说明（英文）

[Installation](../installation.md) · [API](../providers.md) · [CLI](../usage.md) · [Troubleshooting](../troubleshooting.md) · [Development](../development.md)

[Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md) · [MIT](../../LICENSE) · [Third-party notices](../../THIRD_PARTY_NOTICES.md)
