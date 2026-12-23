# WeChat Sticker Album

[English](../../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md)

**一枚のイラストから、24通りのリアクションを。**

ペットの写真やイラストを Codex に送ると、このスキルがポーズとセリフを提案します。内容を確認してから、背景透過スタンプや表紙、チャット用アイコン、バナーを作れます。

![WeChat Sticker Album](../assets/social-preview.png)

[![CI](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml/badge.svg)](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml)
[![MIT](https://img.shields.io/badge/license-MIT-08765b)](../../LICENSE)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-32638c)
[![Version](https://img.shields.io/badge/version-2.3.0-435469)](../../CHANGELOG.md)

## 💬 最初に何を送ればいい？

インストール後、使用許可のある鮮明な画像を1枚添付し、先頭の $ も含めて次の文を送ってください。

```text
$wechat-sticker-album
添付したキャラクターで、グループチャット向けのかわいい WeChat スタンプを24個企画してください。模様と配色は維持し、各スタンプに漢字2～4文字の異なる中国語のセリフを付けてください。各ポーズ、セリフ、画像生成サービスを先に示し、私の承認を待ってください。
```

**一つだけ変えたいとき**

> 14番は眠そうに手を振るポーズにして、セリフは「晚安」にしてください。まず修正案を見せてください。

**内容が決まったら**

> この案で承認します。生成を開始し、ZIP ファイルも作ってください。

![実際に制作した WeChat スタンプ24点](../assets/example.png)

*実際に制作した WeChat スタンプ24点*

[アルバム全体をプレビュー](../assets/preview.jpg) · [Banner](../assets/banner.png)

## 📦 初回セットアップ

Python 3.10 以上とスキル対応の Codex を用意します。リポジトリの Code → Download ZIP からダウンロードして展開し、install.ps1 があるフォルダーでターミナルを開きます。OS に合うコマンドを実行し、インストール後に Codex で新しいチャットを開きます。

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

## 🖼️ 完成したスタンプはどこ？

`outputs/wechat-sticker-album/<run>/`

まず preview.jpg を開きます。アップロード前に文字、キャラクターの特徴、透明部分の境界を確認しましょう。作り直す場合は番号を指定できます。

## 文字なしでも作れる？

「文字なしで」と指定できます。「会話は日本語、スタンプは韓国語で」も可能です。簡体字中国語、繁体字中国語、英語、日本語、韓国語に対応します。通常はメッセージの言語を使い、指定した設定はプロジェクトごとに保存します。「今回だけ」で一時的に変更できます。

## API キーは必要？

内蔵の画像生成機能なら別途キーは不要です。外部サービスはリクエストごとに料金がかかる場合があります。承認前にサービスを確認し、キーはチャットに貼らないでください。

## 詳細ガイド（英語）

[Installation](../installation.md) · [API](../providers.md) · [CLI](../usage.md) · [Troubleshooting](../troubleshooting.md) · [Development](../development.md)

[Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md) · [MIT](../../LICENSE) · [Third-party notices](../../THIRD_PARTY_NOTICES.md)
