---
title: "AI용 캐릭터 시트 만드는 법 — 폰으로 32장 찍고 5장으로 붙이기"
date: 2026-12-14
slug: character-sheet
category: AI 자동화
summary: AI 영상·이미지에서 내 얼굴이 안 바뀌게 하는 캐릭터 시트. 무엇을 몇 장 찍는지, 찍을 때 지킬 것, 무료 붙이기 도구, AI에 넣는 순서까지. 2026년 12월 14일 기준.
insta: "AI 영상에 내 얼굴 넣으려면 이것부터"
---

AI 영상에 내 얼굴을 넣으면 컷마다 얼굴이 조금씩 달라져요. 그걸 막아 주는 게 **캐릭터 시트**예요. 같은 날 찍은 내 사진을 종류별로 한 장에 붙인 거예요. AI로 다시 그린 게 아니라 **진짜 사진을 잘라 붙인 것**이에요.

제가 실제로 만든 시트 5장이에요. 이걸로 밈 영상도 만들었어요: [밈 영상에 내 얼굴 넣기](https://keyfream7001.github.io/1in-sajang/posts/genjutsu-meme/)

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-character-sheet/01_face.jpg" alt="얼굴 고정 시트" style="width:100%;max-width:360px;border-radius:12px">

## 시트 5장 구성

| 시트 | 장수 | 쓰는 곳 |
|---|---|---|
| 얼굴 고정 | 1장 | 정면 얼굴+어깨. **가장 먼저 넣는 기준 사진** |
| 각도 | 6장 | 고개 돌리는 장면 |
| 표정 | 12장 | 말하기·웃기·놀라는 장면 |
| 손 | 9장 | 손 나오는 장면 (AI가 손을 제일 많이 틀려요) |
| 전신 4방향 | 4장 | 서 있는 장면, 옷 실루엣 |

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-character-sheet/03_angles.jpg" alt="각도 6장 시트" style="width:100%;border-radius:12px">

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-character-sheet/02_expressions.jpg" alt="표정 12장 시트" style="width:100%;border-radius:12px">

## 찍을 때 지킬 것

- [ ] **같은 날, 같은 머리, 같은 안경**으로 한 번에 찍기
- [ ] 창가 자연광, 뒤는 흰 벽이나 단색 벽
- [ ] 폰 보정·뷰티 필터 끄기, 후면 카메라 + 타이머(또는 누가 찍어 주기)
- [ ] 상의는 몸에 맞는 것 (어깨선이 보여야 체형이 맞게 나와요)
- [ ] 앞으로 영상에서 입을 옷으로 찍기 (AI는 찍힌 실루엣을 그대로 따라 해요)
- [ ] 얼굴이 화면 위쪽 1/3에 오게, 머리 위가 잘리지 않게

## 찍을 목록 (총 32장)

| 종류 | 찍을 것 |
|---|---|
| 얼굴 고정 1 | 정면, 무표정, 어깨까지 |
| 각도 6 | 정면 · 45도 왼쪽 · 45도 오른쪽 · 왼쪽 옆 · 오른쪽 옆 · 살짝 위에서 |
| 표정 12 | 기본 · 미소 · 크게 웃음 · 말하는 중(입 벌림) · 놀람 · 진지 · 의아 · 찡그림 · 윙크 · 입 크게 · 한숨 · 자신감 |
| 손 9 | 엄지척 · 가리키기 · 손바닥 · 브이 · 오케이 · 폰 든 손 · 턱 괴기 · 박수 · 손 흔들기 |
| 전신 4 | 정면 · 45도 · 옆 · 반대 45도 (머리부터 발끝까지) |

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-character-sheet/04_hands.jpg" alt="손 9장 시트" style="width:100%;max-width:480px;border-radius:12px">

## 한 장으로 붙이기 — 무료 도구

[캐릭터 시트 만들기 도구 열기](https://keyfream7001.github.io/1in-sajang/sheet-maker/)

1. 시트 종류를 고르고
2. 사진을 순서대로 고르고
3. 얼굴이 잘리면 위치를 맞춘 뒤
4. 저장하면 끝이에요.

사진은 서버로 올라가지 않고 내 폰 안에서만 붙여져요. **글자 라벨은 일부러 안 넣어요.** 라벨이 있으면 AI 결과에 글자가 따라 나올 때가 있어요.

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-character-sheet/00_turnaround.jpg" alt="전신 4방향 시트" style="width:100%;border-radius:12px">

## AI에 넣는 순서

1. **얼굴 고정**을 제일 먼저
2. **각도** 시트
3. 장면에 맞게 표정·손·전신 추가

힉스필드 Genjutsu에선 시트 3장(각도·표정 등) + 얼굴 사진 몇 장 + 전신을 함께 넣었어요. 자세한 세팅은 [밈 영상에 내 얼굴 넣기](https://keyfream7001.github.io/1in-sajang/posts/genjutsu-meme/)에 있어요.

## 제가 한 실수

시트를 찍고 나서 **머리를 깎았어요.** 그랬더니 AI가 옛날 머리로 만들더라고요. 지금 머리를 앞·오른쪽·뒤·왼쪽 4장 다시 찍어서 같이 넣고, 프롬프트에 "지금 머리만 써"라고 적어서 해결했어요. **머리·안경이 바뀌면 그 부분 사진만 다시 찍어 추가하세요.**

## 꼭 지킬 것

- **내 얼굴만** 쓰세요. 남의 사진으로 시트를 만들면 안 돼요.
- 원본 사진은 한 폴더에만 두고 함부로 공유하지 마세요.
- AI로 만든 영상엔 AI로 만들었다고 표시해 주세요.
