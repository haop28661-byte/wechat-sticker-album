# WeChat Sticker Album

[English](../../README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

**一張角色圖，24 種群組神回覆。從「收到」到「先溜了」，讓你的角色替你說。**

把寵物照片或角色插畫傳給 Codex，這個 Skill 會先設計整套貼圖的動作和配字。你確認後才開始製作，還能一併產出透明背景貼圖、專輯封面、聊天圖示和橫幅。

![WeChat Sticker Album](../assets/social-preview.png)

[![CI](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml/badge.svg)](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml)
[![MIT](https://img.shields.io/badge/license-MIT-08765b)](../../LICENSE)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-32638c)
[![Version](https://img.shields.io/badge/version-2.3.0-435469)](../../CHANGELOG.md)

## 💬 第一次用，該傳什麼給 Codex？

安裝後，在對話中上傳一張清晰且有權使用的角色圖，再複製下方訊息送出。請保留開頭的 $。

```text
$wechat-sticker-album
用我上傳的角色規劃 24 張適合群組聊天的微信貼圖，風格軟萌可愛。保留角色的花紋和配色，每張配 2～4 個漢字，詞句不要重複。先列出每張的動作、配字及使用的繪圖服務，等我確認後再製作。
```

**想修改某一張？**

> 第 14 張改成睏得睜不開眼，揮手說「晚安」。先讓我看修改後的方案。

**滿意後怎麼回覆？**

> 確認依照這版方案開始製作，完成後請附上 ZIP 壓縮檔。

![實際成品展示 · 24 張微信貼圖](../assets/example.png)

*實際成品展示 · 24 張微信貼圖*

[查看完整專輯，含封面、橫幅與贊賞素材](../assets/preview.jpg) · [Banner](../assets/banner.png)

## 📦 首次安裝

準備 Python 3.10 以上版本及支援 Skill 的 Codex。在專案首頁點選 Code → Download ZIP，解壓縮後在包含 install.ps1 的資料夾開啟終端機。依作業系統執行下方指令，為目前使用者安裝，再開啟新的 Codex 對話。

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

## 🖼️ 完成後去哪裡找？

`outputs/wechat-sticker-album/<run>/`

先開啟 preview.jpg 預覽整套貼圖。上傳前請檢查文字、角色特徵與透明邊緣。想重做時，直接告訴 Codex 貼圖編號即可。

## 可以不加字嗎？

可以，直接說「貼圖不要文字」。也可以說「用繁體中文和我對話，貼圖配日文」。對話和配字都支援簡中、繁中、英文、日文與韓文。預設跟隨訊息語言，偏好依專案儲存。加上「僅限這次」即可暫時切換。

## 需要 API 金鑰嗎？

使用內建繪圖功能無需另設金鑰。外部服務可能按次收費，請在確認前查看服務名稱。不要把金鑰貼到對話中。

## 進階說明（英文）

[Installation](../installation.md) · [API](../providers.md) · [CLI](../usage.md) · [Troubleshooting](../troubleshooting.md) · [Development](../development.md)

[Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md) · [MIT](../../LICENSE) · [Third-party notices](../../THIRD_PARTY_NOTICES.md)
