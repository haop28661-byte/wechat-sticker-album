# WeChat Sticker Album

[English](../../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어**

**캐릭터 한 장으로 단체 채팅에서 쓸 24가지 반응을 만들어 보세요.**

반려동물 사진이나 캐릭터 그림을 Codex에 보내면 이 스킬이 동작과 문구를 먼저 제안합니다. 승인하면 배경이 투명한 스티커와 표지, 채팅 아이콘, 배너까지 만들 수 있어요.

![WeChat Sticker Album](../assets/social-preview.png)

[![CI](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml/badge.svg)](https://github.com/haop28661-byte/wechat-sticker-album/actions/workflows/ci.yml)
[![MIT](https://img.shields.io/badge/license-MIT-08765b)](../../LICENSE)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-32638c)
[![Version](https://img.shields.io/badge/version-2.3.0-435469)](../../CHANGELOG.md)

## 💬 처음에 어떤 메시지를 보내나요?

설치 후 사용 권한이 있는 선명한 이미지 한 장을 첨부하고 아래 내용을 첫 글자 $까지 복사해 보내세요.

```text
$wechat-sticker-album
첨부한 캐릭터로 단체 채팅용 위챗 스티커 24개를 귀여운 스타일로 기획해 주세요. 무늬와 색상을 유지하고 각각 한자 2~4자로 된 서로 다른 중국어 문구를 넣어 주세요. 각 동작과 문구, 이미지 생성에 쓸 서비스를 먼저 보여 주고 제가 승인할 때까지 기다려 주세요.
```

**하나만 수정하려면?**

> 14번은 졸린 눈으로 손을 흔들게 하고 문구는 ‘晚安’으로 바꿔 주세요. 수정한 기획안을 먼저 보여 주세요.

**마음에 들면?**

> 이 기획안을 승인합니다. 생성을 시작하고 ZIP 파일도 만들어 주세요.

![실제 완성된 위챗 스티커 24개](../assets/example.png)

*실제 완성된 위챗 스티커 24개*

[전체 앨범 미리보기](../assets/preview.jpg) · [Banner](../assets/banner.png)

## 📦 처음 설치하기

Python 3.10 이상과 스킬을 지원하는 Codex가 필요합니다. 저장소에서 Code → Download ZIP을 선택하고 압축을 푼 뒤 install.ps1이 있는 폴더에서 터미널을 여세요. 운영체제에 맞는 명령어로 현재 사용자 계정에 설치한 후 Codex에서 새 채팅을 시작하세요.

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

## 🖼️ 완성된 파일은 어디에 있나요?

`outputs/wechat-sticker-album/<run>/`

preview.jpg를 먼저 열어 보세요. 업로드 전에 문구, 캐릭터 특징, 투명한 테두리를 확인하세요. 다시 만들고 싶은 스티커는 번호로 지정할 수 있습니다.

## 글자 없이 만들 수 있나요?

“문구 없이 만들어 주세요” 또는 “대화는 한국어로, 문구는 일본어로 해 주세요”라고 요청하세요. 중국어 간체와 번체, 영어, 일본어, 한국어를 지원합니다. 기본적으로 메시지 언어를 따르며 설정은 프로젝트별로 저장됩니다. “이번만”이라고 하면 일시적으로 변경됩니다.

## API 키가 필요한가요?

내장 이미지 생성 기능에는 별도 키가 필요 없습니다. 외부 서비스는 요청마다 요금이 발생할 수 있으니 승인 전에 확인하세요. 키는 채팅에 붙여 넣지 마세요.

## 상세 안내（영어）

[Installation](../installation.md) · [API](../providers.md) · [CLI](../usage.md) · [Troubleshooting](../troubleshooting.md) · [Development](../development.md)

[Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md) · [MIT](../../LICENSE) · [Third-party notices](../../THIRD_PARTY_NOTICES.md)
