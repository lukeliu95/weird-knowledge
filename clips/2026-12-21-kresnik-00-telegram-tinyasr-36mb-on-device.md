---
title: "Telegram 开源 36MB 的端侧语音识别 TinyASR（含韩语错误率对比）"
author: "박호성(Hosung Park), Ph.D (@Kresnik_00)"
url: https://x.com/Kresnik_00/status/2134596184086110660
source: X
published: 2026-12-20 10:26 UTC
saved: 2026-12-21
why: "X 点赞（批量导入）"
related_principles: []
status: 未整理
kind:
topic:
roots: []
---

## 原文

음성인식 모델 하나가 36MB인데, 한국어까지 받아 적네요.

텔레그램이 12월 17일에 TinyASR을 허깅페이스에 올렸어요. 모델을 INT4로 줄인 받아쓰기 모델이고, 75개 언어를 지원합니다. 언어마다 파일은 30~38MB 정도이고, 한국어 모델은 36.0MB예요. 같은 벤치마크 표에서 Whisper large-v3는 3.1GB, 애플 받아쓰기는 약 540MB로 적혀 있어요.

말하는 동안에는 실시간으로 받아 적고, 녹음이 끝나면 전체를 한 번 더 읽어서 고친대요. 휴대폰, 데스크톱, 브라우저에서 기기 안에서 돌리는 걸 목표로 만든 모델입니다.

TinyASR가 직접 공개한 벤치마크의 한국어 글자 오류율이에요.

FLEURS에서는 TinyASR 5.51, 애플 음성인식 5.34, 애플 받아쓰기 8.47, Whisper large-v3 4.91이었어요.
Common Voice 17에서는 TinyASR 5.06, 애플 음성인식 6.37, 애플 받아쓰기 15.90, Whisper large-v3 6.17이었고요.
Zeroth-Korean에서는 TinyASR 5.68, 애플 음성인식 6.09, Whisper large-v3 4.24예요. 애플 음성인식보다는 조금 낫고, 큰 Whisper보다는 밀립니다.

받아쓰기는 빠른 것보다 안 한 말을 안 적는 게 먼저라, 용량만 보고 고르기보다는 한국어 오류율을 같이 보는 게 낫겠네요.

문장부호랑 단어별 시각도 붙여 주고, 300자가 넘는 글은 문단도 나눠 준대요. 라이선스는 GPL v3라서, 이 모델이나 라이브러리를 앱에 넣어 배포하면 앱 소스도 공개해야 합니다.

> 媒体：
> - https://video.twimg.com/amplify_video/2134596164007923712/vid/avc1/1080x1080/ruVQiqIrXJtt-_BE.mp4?tag=29

## 溯源

