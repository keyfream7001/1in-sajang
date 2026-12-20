---
title: "힉스필드 Genjutsu로 밈 영상에 내 얼굴 넣기 — 모션 영상·프롬프트·사진 세팅"
date: 2026-12-14
slug: genjutsu-meme
category: AI 자동화
summary: 유행하는 밈 춤 영상을 내 얼굴로 바꾸는 법. 따라 할 모션 영상(다운로드), 넣은 사진 12장 구성, 프롬프트에 추가한 문단 3개, 실제 화면 캡처까지. 2026년 12월 14일 기준.
insta: "네이버에 제 이름 치면 가수로 나와요"
---

릴스에서 보신 영상 만드는 법이에요. 제가 직접 한 그대로 적었어요.

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-genjutsu-meme/result.jpg" alt="힉스필드로 만든 결과 화면" style="width:100%;max-width:360px;border-radius:12px">

> 먼저 알아둘 것: 힉스필드 화면·크레딧·무료 혜택은 자주 바뀌어요. 아래 숫자는 2026년 12월 14일 제 화면 기준이에요.

## 준비물 3가지

| 준비물 | 내용 |
|---|---|
| 모션 영상 | 따라 할 춤·동작 영상. 아래에서 제 영상을 받아 쓰면 돼요 |
| 내 사진 | 얼굴 정면·측면·뒷머리·전신 사진 10~12장 ([캐릭터 시트 만드는 법](https://keyfream7001.github.io/1in-sajang/posts/character-sheet/)) |
| 프롬프트 | 아래 4번 복사해서 [ ]만 바꾸기 |

## 1. 모션 영상 받기

<a href="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-genjutsu-meme/motion_ref_30s.mp4" download>모션 영상 받기 (30초, 720p, 소리 없음)</a>

제가 만든 결과 영상이에요. 힉스필드는 영상 속 **동작만** 가져가고 얼굴은 내 사진으로 바꿔요. 그래서 제 영상을 넣어도 결과에는 여러분 얼굴이 나와요.

- 남의 릴스를 내려받아 쓰는 것보다 이 파일이 편하고 안전해요. 남의 영상은 그 사람 저작물이라 함부로 받아 쓰면 문제가 될 수 있어요.
- 글자가 없는 깨끗한 영상이라 자막 지우는 과정도 필요 없어요.
- 배경을 그대로 두면 제 부엌이 나와요. 배경을 바꾸고 싶으면 4번 아래 배경 문단을 보세요.

## 2. 힉스필드에서 세팅하기

1. 힉스필드 가입 → 위 메뉴 **비디오** → **영상 만들기**
2. **Higgsfield Genjutsu** → **모션 트랜스퍼** 선택
3. **모션 레퍼런스**에 받은 영상 넣기
4. **캐릭터 및 오브젝트**에 내 사진 넣기
5. **프롬프트** 켜고 4번 프롬프트 붙여넣기
6. 품질 **720p** → **생성하기**

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-genjutsu-meme/panel.jpg" alt="힉스필드 Genjutsu 모션 트랜스퍼 세팅 화면" style="width:100%;max-width:320px;border-radius:12px">

크레딧: 제 화면에선 720p 기준 **182크레딧**이었어요(영상 길이에 따라 달라질 수 있어요). 가입하면 첫 생성 1번은 무료로 해 볼 수 있었어요(바뀔 수 있어요). 무료 1번을 쓸 거라 사진과 프롬프트를 꼼꼼히 준비하고 누르세요.

## 3. 내 사진 12장 이렇게 넣었어요

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-genjutsu-meme/photos.jpg" alt="넣은 사진 12장" style="width:100%;max-width:480px;border-radius:12px">

| 줄 | 넣은 사진 | 이유 |
|---|---|---|
| 1줄 | 얼굴 정면 가까이 2장, 상반신 정면 1장 | 얼굴이 제일 중요해요 |
| 2줄 | 오른쪽·뒤·왼쪽 머리, 전신 앞·옆 | 고개 돌릴 때 머리 모양 유지 |
| 3줄 | 표정 모음 캐릭터 시트 3장, 실내 사진 1장 | 입 크게 벌리는 표정 대비 |

**지금 머리 사진을 꼭 넣으세요.** 저는 캐릭터 시트를 머리 깎기 전에 찍어서, 지금 머리(앞·오른쪽·뒤·왼쪽 4장)를 따로 찍어 넣었어요. 옛날 머리 사진만 있으면 옛날 머리로 나와요.

## 4. 프롬프트

제가 쓰는 프롬프트예요. 통째로 복사해서 붙여넣고 **[ ] 안만 내 것으로** 바꾸세요. 모션 영상과 내 사진이 같이 들어가기 때문에 길게 쓸 필요는 없어요. 지킬 것만 분명하게 적었어요.

```
Motion transfer: put me into the motion video. Vertical 9:16, photorealistic.

[INPUTS]
- Motion video: use it ONLY for body movement, gestures, timing, camera, framing and the room.
- My photos: use them ONLY for who I am (face, hair, glasses, body shape, clothes).
- Never mix the two people. The person in the motion video must disappear completely.

[WHO]
- The performer is the person in my photos in every frame, including close-ups, turns and fast moves.
- Keep my real face: face shape, eyes, eyebrows, nose, lips, jaw, skin tone and age. No beautifying, no slimming, no aging.
- Big expressions (open mouth, shouting, laughing) must still look like me. If they would change my face, make the expression smaller, not my face different.
- Hair: [describe your current hair, e.g. black two-block cut, short sides, longer top combed back]. Use only these current hair photos: [front file name], [right side file name], [left side file name], [back file name]. Ignore the hair in any older photo.
- Glasses: [describe your glasses, e.g. thin gold round frames]. Keep them on and unchanged in every frame. (Delete this line if you do not wear glasses.)

[MOTION]
- Copy every movement of the motion video in order and on time: arms, hands, fingers, head, shoulders, steps, lean and turns.
- Same speed and same length. No new moves, no cuts, no slow motion, no pauses.
- Mouth and face move at the same moments as the original performer.

[CLOTHES]
- Pick one outfit from my photos and keep it the same for the whole video. Plain fabric, no logos or letters.

[ROOM]
- Keep the motion video's room exactly as it is: walls, furniture, light and camera framing. Only the person changes.
- Fill in any area the original performer covered so nothing of them is left.

[OUTPUT]
- Vertical 9:16 full frame (1080x1920 if possible). No black bars, no borders.
- No text anywhere: no captions, subtitles, letters, numbers, logos or watermarks.
- Natural hands with five fingers, stable face, no flicker, no melting, no warping background.

[MOST IMPORTANT, IN ORDER]
1. It looks like me in every frame.
2. Current hair and glasses stay the same.
3. The motion and timing match the motion video.
4. The room stays the same and there is no text.
```

[ ] 바꾸는 곳은 3군데예요.

| 바꿀 곳 | 어떻게 |
|---|---|
| Hair 설명 | 지금 머리를 영어로 짧게. 모르겠으면 "short black hair" 정도도 괜찮아요 |
| 머리 사진 파일 이름 | 올린 사진 이름 그대로 (예: IMG_1312.JPG) |
| Glasses | 안경 모양. 안경 안 쓰면 그 줄을 지우세요 |

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-genjutsu-meme/result_info.jpg" alt="생성 정보 화면" style="width:100%;max-width:260px;border-radius:12px">

### 배경을 내 공간으로 바꾸고 싶으면

[ROOM] 부분을 이걸로 바꾸고, 사진 넣을 때 빈 배경 사진 1장을 같이 넣으세요.

```
[ROOM]
- Replace the room with the empty background photo I attached. Match its light and perspective, and place me naturally with real shadows.
- Keep the camera framing and camera movement of the motion video.
```

## 5. 만든 뒤 편집

1. 결과 영상을 받아요.
2. 자막을 넣어요. 춤 박자에 맞춰 짧게 끊으면 재밌어요.
3. 음악은 영상에 넣지 말고 **인스타 올릴 때 원래 밈 음원을 골라** 넣어요. 시작점을 처음으로 두면 박자가 맞아요.

## 잘 안 나올 때

| 증상 | 해결 |
|---|---|
| 얼굴이 내가 아님 | 얼굴 정면 사진을 더 넣고, 화질 낮은 사진은 빼요 |
| 옛날 머리로 나옴 | 지금 머리 4방향 사진 + Hair 줄에 파일 이름 |
| 안경이 사라짐 | Glasses 줄 확인 |
| 배경이 바뀜 | [ROOM] 부분 확인 |
| 글자가 생김 | [OUTPUT]의 No text 줄 확인 |
