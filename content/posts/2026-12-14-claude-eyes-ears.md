---
title: "클로드에 눈과 귀 달기 — 영상 분석 도구 5개 설치하는 법 (맥·윈도우)"
date: 2026-12-14
slug: claude-eyes-ears
category: AI 자동화
summary: 클로드한테 릴스 링크만 주면 영상을 못 봐요. 무료 오픈소스 5개(yt-dlp, Agent Reach, watch, earshot, OpenMontage)를 맥이나 윈도우에 깔아서 클로드 코드가 영상을 보고 듣게 만드는 법. 복사해서 붙여넣는 명령어와 확인 방법까지. 2026년 12월 14일 기준.
insta: "제발 릴스 링크 그냥 주지 마세요"
---

릴스에서 보신 방법이에요. 제가 맥에 직접 깔아 본 그대로 적었어요. 설치는 3분 걸렸어요.

<div style="display:flex;gap:12px;margin:24px 0"><a href="#mac" style="flex:1;text-align:center;padding:16px 10px;border-radius:14px;background:#111;color:#fff;font-weight:800;font-size:18px;text-decoration:none">맥 설치 보기</a><a href="#windows" style="flex:1;text-align:center;padding:16px 10px;border-radius:14px;background:#0067c0;color:#fff;font-weight:800;font-size:18px;text-decoration:none">윈도우 설치 보기</a></div>

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-claude-eyes-ears/link_fail.jpg" alt="클로드에 인스타 링크를 줬더니 열 수 없다고 답한 화면" style="width:100%;max-width:480px;border-radius:12px">

> 먼저 알아둘 것: 이 도구들은 **내 컴퓨터의 클로드 코드(Claude Code)** 에서 써요. claude.ai 채팅창에서는 안 돼요. 클로드 코드는 유료 구독이 있어야 해요. 도구 자체는 모두 무료 공개 프로그램이에요.

## 왜 필요하냐면

클로드한테 릴스 링크를 주면 인스타가 막아서 페이지를 못 열어요. 열리는 영상이라도 제목이랑 설명 글자만 읽어요. 터진 영상이 왜 터졌는지는 **몇 초에 컷이 바뀌고, 어디에 효과음이 들어가는지** 같은 데 있는데, 그걸 하나도 못 봐요.

## 도구 5개

| 하는 일 | 도구 | 깃허브 별 (12/14 기준) |
|---|---|---|
| 받기 | yt-dlp — 영상·소리 내려받기 | 약 21.5만 |
| 찾기 | Agent Reach — 유튜브·깃허브·웹 찾아 읽기 | — |
| 보기 | watch — 영상을 장면별로 보고 대사와 맞춰 보기 | 약 2.36만 |
| 듣기 | earshot — 효과음·음악·무음 구간을 초 단위로 듣기 | 약 7,100 |
| 만들기 | OpenMontage — 영상 기획·제작 | — |

<div style="display:flex;gap:12px;margin:24px 0"><a href="#mac" style="flex:1;text-align:center;padding:16px 10px;border-radius:14px;background:#111;color:#fff;font-weight:800;font-size:18px;text-decoration:none">맥 설치 보기</a><a href="#windows" style="flex:1;text-align:center;padding:16px 10px;border-radius:14px;background:#0067c0;color:#fff;font-weight:800;font-size:18px;text-decoration:none">윈도우 설치 보기</a></div>

<h2 id="mac">맥 설치</h2>

### 설치 전에 확인

터미널(응용 프로그램 → 유틸리티 → 터미널)을 열고 아래를 붙여넣어요. 전부 버전이 나오면 통과예요.

```
brew --version && python3 --version && node --version && ffmpeg -version | head -1 && git --version && uv --version && claude --version
```

없는 게 있으면 이걸로 깔아요. (Homebrew가 이미 있을 때)

```
brew install python node ffmpeg git uv
```

- Homebrew(brew)가 없으면 [brew.sh](https://brew.sh) 첫 화면의 설치 줄을 먼저 실행하세요. 이때만 맥 비밀번호를 물어요.
- `claude` 가 없으면 클로드 코드부터 설치하세요.

### 설치 (블록 하나씩 붙여넣기)

**1) yt-dlp — 받기**

```
brew install yt-dlp
```

**2) Agent Reach — 찾기** (PyPI의 agent-reach는 다른 프로젝트예요. 꼭 아래 깃허브 주소로)

```
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
uv tool update-shell
```

↑ 끝나면 터미널 창을 닫고 새로 연 뒤:

```
agent-reach setup
```

**3) watch — 보기**

```
claude plugin marketplace add bradautomates/claude-video
claude plugin install watch@claude-video
```

**4) earshot — 듣기** (맥은 pip 설치가 막히는 경우가 많아서 uv로 깔아요)

```
npx skills add Leonxlnx/earshot -g -a claude-code -y
uv tool install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch
```

듣기 모델을 받느라 약 1.1GB를 내려받아요. 디스크는 2.2GB 정도 여유가 있어야 해요.

**5) OpenMontage — 만들기**

```
cd ~/Documents && git clone https://github.com/calesthio/OpenMontage.git && cd OpenMontage && make setup
```

`make` 가 없다고 나오면 뜨는 창에서 "설치"를 누르세요(개발자 도구).

### 잘 깔렸는지 확인

```
yt-dlp --version; agent-reach version; claude plugin list | grep -i watch; earshot --version; ls ~/Documents/OpenMontage | head -3
```


<h2 id="windows">윈도우 설치</h2>

> 저는 맥에서 직접 깔아 봤고, 윈도우는 각 프로젝트 안내대로 정리한 거예요. 막히면 아래 [잘 안 될 때](#trouble)를 보세요.

**PowerShell**(시작 → "PowerShell" 검색)을 열고 블록 하나씩 붙여넣어요. 설치 중 "변경을 허용할까요?" 창이 뜨면 "예"를 누르세요.

### 설치 전에 확인

```
python --version; node --version; ffmpeg -version | Select-Object -First 1; git --version; uv --version; claude --version
```

없는 게 있으면 winget으로 깔아요. (Python 3.10 이상, Node.js 22 이상)

```
winget install --id Python.Python.3.12 --exact
winget install --id OpenJS.NodeJS.LTS --exact
winget install --id Gyan.FFmpeg --exact
winget install --id Git.Git --exact
winget install --id astral-sh.uv --exact
```

깔고 나면 PowerShell 창을 닫고 새로 여세요. `claude` 가 없으면 클로드 코드부터 설치하세요.

### 설치

**1) yt-dlp — 받기**

```
winget install --id yt-dlp.yt-dlp --exact
winget install --id DenoLand.Deno --exact
```

**2) Agent Reach — 찾기** (PyPI의 agent-reach는 다른 프로젝트예요)

```
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
uv tool update-shell
```

↑ PowerShell 창을 닫고 새로 연 뒤:

```
agent-reach setup
```

**3) watch — 보기**

```
claude plugin marketplace add bradautomates/claude-video
claude plugin install watch@claude-video
```

**4) earshot — 듣기**

```
npx skills add Leonxlnx/earshot -g -a claude-code -y
uv tool install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch
```

**5) OpenMontage — 만들기**

```
cd $HOME\Documents; git clone https://github.com/calesthio/OpenMontage.git; cd OpenMontage
```

윈도우에는 보통 `make` 가 없어요. [OpenMontage 깃허브](https://github.com/calesthio/OpenMontage) 첫 화면(README)의 **Windows PowerShell** 설치 줄을 그대로 붙여넣으세요.

### 잘 깔렸는지 확인

```
yt-dlp --version; agent-reach version; claude plugin list | Select-String watch; earshot --version; Get-ChildItem $HOME\Documents\OpenMontage | Select-Object -First 3
```

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-claude-eyes-ears/install_log.jpg" alt="설치 기록 화면" style="width:100%;max-width:480px;border-radius:12px">

## 이렇게 써요

터미널(윈도우는 PowerShell)에서 `claude` 를 치거나 클로드 데스크톱 앱의 Code에서:

```
/watch [영상 주소 또는 내 컴퓨터의 영상 파일] 이 영상을 초 단위 표로 정리해 줘. 시간 | 화면 | 자막 | 말 | 소리(효과음 위치) | 컷 전환. 소리는 earshot으로 들어 줘.
```

제가 221만 회 터진 37초 릴스를 이렇게 뜯어봤더니 컷 약 20번, 또렷한 효과음 15~20번이 나왔어요. 컷이 바뀌는 순간마다 소리가 0.1초 안으로 딱 맞춰져 있었고요. 이걸 보고 제 편집 리듬을 바꿨어요.

<img src="https://keyfream7001.github.io/1in-sajang/media/2026-12-14-claude-eyes-ears/analysis_table.jpg" alt="초 단위 분석 표" style="width:100%;max-width:480px;border-radius:12px">

## 꼭 알아둘 것

- 남의 영상은 **분석용으로만** 쓰고, 받은 파일은 다 쓰면 지우세요. 다시 올리면 안 돼요. 인스타 영상 내려받기는 인스타 약관에 걸릴 수 있어요.
- 형식(훅·구조·컷 리듬)은 배워도 되지만 대사·편집을 그대로 베끼지 마세요.
- 설치 명령은 각 프로젝트 깃허브 안내를 맥에 맞게 정리한 거예요. 업데이트되면 바뀔 수 있으니 안 되면 각 깃허브 첫 화면을 확인하세요: [yt-dlp](https://github.com/yt-dlp/yt-dlp) · [Agent Reach](https://github.com/Panniantong/Agent-Reach) · [watch](https://github.com/bradautomates/claude-video) · [earshot](https://github.com/Leonxlnx/earshot) · [OpenMontage](https://github.com/calesthio/OpenMontage)

<h2 id="trouble">잘 안 될 때</h2>

| 증상 | 해결 |
|---|---|
| `command not found: agent-reach` | 터미널을 닫고 새로 열기 (`uv tool update-shell` 다음에 필요) |
| `externally-managed-environment` 에러 | pip 대신 위의 `uv tool install` 줄로 |
| `claude: command not found` | 클로드 코드를 먼저 설치 |
| 윈도우에서 명령을 못 찾는다고 나옴 | 설치 후 PowerShell 창을 닫고 새로 열기 |
| 윈도우 `make` 없음 | OpenMontage README의 Windows PowerShell 줄 사용 |
| 인스타 영상이 안 받아짐 | 로그인 필요한 영상이에요. 내 화면 녹화 파일을 `/watch` 에 넣으세요 |
