#!/usr/bin/env python3
"""1인사장 자료실 빌더: content/posts/*.md → posts/<slug>/index.html, index.html, sitemap.xml

사용: pip install markdown && python3 build.py
글 머리(front matter): title, date(YYYY-MM-DD), slug(영문), category, summary, insta(선택), promo(선택: cardnews)
"""
import pathlib, re, html, datetime, os, sys, shutil
import markdown

OLD_SITE = "https://keyfream7001.github.io/1in-sajang"  # 깃허브 주소(되돌릴 때 기준)
SITE = os.environ.get("SITE_URL", OLD_SITE).rstrip("/")  # Cloudflare: SITE_URL=https://새도메인
NAME = "1인사장"
INSTA = "https://www.instagram.com/1in.sajang/"
ROOT = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]).resolve() if "--out" in sys.argv else ROOT
SKIP = {".git", "content", "build.py", "README.md", "requirements.txt", ".nojekyll"}
AVATAR = "assets/avatar_lime.jpg"

CSS = ""  # styles live in assets/site.css

CATS = [("ai", "AI 자동화"), ("insta", "인스타 운영"), ("money", "돈·세금"), ("work", "가격·일")]
CAT_SLUG = {n: k for k, n in CATS}
HIDDEN = {"money"}  # 목록에서 숨김(글 주소는 유지). 2026-12-20 존님 지시
SHOWN = [(k, n) for k, n in CATS if k not in HIDDEN]

def thumb(m):
    k = CAT_SLUG[m["category"]]
    for name in (m["slug"], f"cat-{k}"):
        if (ROOT / "assets/thumb" / f"{name}.jpg").exists():
            return f"{SITE}/assets/thumb/{name}.jpg"
    return ""
CAT_DESC = {
    "ai": "클로드·뮤즈·피클·제미나이·GPT로 일 줄이는 법",
    "insta": "인스타 세팅, 릴스 기획, 자동 DM, 멈춤 대비",
    "money": "통장, 세금, 카드값, 증빙, 사장 월급",
    "work": "단가, 견적, 수정 범위, 반품 안내, 시간 계산",
}
FEATURED = ["cardnews-order", "comment-dm", "owner-ai-tasks"]
CSS_VER = 6

def page(title, desc, body, url, og_type="website"):
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0d0b16">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{AVATAR}">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{SITE}/assets/site.css?v={CSS_VER}">
<link rel="stylesheet" href="{SITE}/assets/motion.css?v=2">
<!-- AdSense 승인 후 여기에 스크립트 추가 -->
</head>
<body>
<header><div class="bar">
<a class="brand" href="{SITE}/"><img src="{SITE}/{AVATAR}" alt="" width="36" height="36"><span>{NAME} 자료실</span></a>
<nav><a href="{SITE}/cardnews/">카드뉴스</a><a class="ig" href="{INSTA}">인스타</a></nav>
</div></header>
<main>
{body}
</main>
<footer>© {datetime.date.today().year} {NAME} · <a href="{INSTA}">@1in.sajang</a> · <a href="{SITE}/privacy/">개인정보처리방침</a> · 이 사이트의 자료는 일반 정보이며 세무·법률 자문이 아닙니다.</footer>
<script src="{SITE}/assets/copy.js?v=2"></script>
<script src="{SITE}/assets/motion.js?v=4" defer></script>
</body>
</html>
"""

def parse(p):
    raw = p.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = {k: (v[1:-1] if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'" else v) for k, v in re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M)}
    return meta, m.group(2).strip()

def to_html(md):
    out = markdown.markdown(md, extensions=["tables","fenced_code"])
    out = re.sub(r"<li>\[ \]\s*", '<li class="task"><input type="checkbox" aria-label="체크"> ', out)
    out = re.sub(r"<li>\[x\]\s*", '<li class="task"><input type="checkbox" checked aria-label="체크"> ', out)
    out = out.replace("<p><em>", '<p class="note"><em>', 1) if "<p><em>" in out else out
    def lab(m):
        t = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
        def row(r):
            i = [0]
            def cell(c):
                k = i[0]; i[0] += 1
                return f'<td data-label="{html.escape(heads[k]) if k < len(heads) else ""}"' 
            return re.sub(r"<td(?=[ >])", cell, r.group(0))
        t = re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
        t = re.sub(r"(<td[^>]*>)(.*?)(</td>)", lambda m: f"{m.group(1)}<span>{m.group(2)}</span>{m.group(3)}", t, flags=re.S)
        return f'<div class="tbl">{t}</div>'
    out = re.sub(r"<table>.*?</table>", lab, out, flags=re.S)
    return out

CTA = f"""<div class="cta"><img src="{SITE}/{AVATAR}" alt="" width="68" height="68">
<div><b>AI로 일 줄이는 법</b>을 릴스·카드뉴스로 올려요. 직접 해 본 것만요.<br>게시물에 <b>아무 댓글</b>이나 남기면 이런 정리본을 DM으로 보내드려요.<br>
<a href="{INSTA}">@1in.sajang 팔로우하기</a></div></div>"""

def promo(small=False):
    cls = "promo small" if small else "promo"
    return f"""<aside class="{cls}"><img src="{SITE}/cardnews/img/c01.jpg" alt="승인만 누르는 카드뉴스 예시" width="108" height="135">
<div><span class="lbl">1인사장이 만든 서비스</span><h3>승인만 누르는 카드뉴스</h3><p>순서대로 세팅하기 번거롭다면. 주제·제작·업로드는 AI가, 사장님은 승인만.</p>
<a class="btn" href="{SITE}/cardnews/">자세히 보기 →</a></div></aside>"""

def chips(active, counts, total):
    out = [f'<a class="chip{" on" if active is None else ""}" href="{SITE}/">전체<em>{total}</em></a>']
    for k, n in SHOWN:
        out.append(f'<a class="chip{" on" if active == k else ""}" href="{SITE}/category/{k}/">{n}<em>{counts[k]}</em></a>')
    return '<nav class="chips" aria-label="카테고리">' + "".join(out) + "</nav>"

def card(m, big=False):
    k = CAT_SLUG[m["category"]]
    cls = "card big" if big else "card"
    t = thumb(m)
    img = ""
    return (f'<li><a class="{cls}" href="{SITE}/posts/{m["slug"]}/">{img}<span class="tag">{html.escape(m["category"])}</span>'
            f'<h3>{html.escape(m["title"])}</h3><p>{html.escape(m.get("summary",""))}</p><time datetime="{m["date"]}">{m["date"]}</time></a></li>')

def main():
    if OUT != ROOT:  # 배포본 따로 만들기: 정적 파일 복사
        if OUT.exists(): shutil.rmtree(OUT)
        shutil.copytree(ROOT, OUT, ignore=lambda d, names: [n for n in names if pathlib.Path(d) == ROOT and (n in SKIP or (ROOT / n).resolve() == OUT)])
    posts = []
    for p in sorted((ROOT / "content/posts").glob("*.md")):
        meta, md = parse(p)
        assert meta.get("category") in CAT_SLUG, (p.name, meta.get("category"))
        posts.append((meta, md))
    posts.sort(key=lambda x: x[0]["date"], reverse=True)
    metas = [m for m, _ in posts]
    by_cat = {k: [m for m in metas if CAT_SLUG[m["category"]] == k] for k, _ in CATS}
    counts = {k: len(v) for k, v in by_cat.items()}
    total = sum(v for k, v in counts.items() if k not in HIDDEN)
    by_slug = {m["slug"]: m for m in metas}

    for meta, md in posts:
        slug = meta["slug"]; url = f"{SITE}/posts/{slug}/"
        k = CAT_SLUG[meta["category"]]
        insta = f' · 인스타 「{html.escape(meta["insta"])}」 자료' if meta.get("insta") else ""
        cat_url = f"{SITE}/" if k in HIDDEN else f"{SITE}/category/{k}/"
        head = (f'<a class="tag" href="{cat_url}">{html.escape(meta["category"])}</a>'
                f'<h1>{html.escape(meta["title"])}</h1><div class="meta"><time datetime="{meta["date"]}">{meta["date"]}</time>{insta}</div>')
        own = ROOT / "assets/thumb" / f"{slug}.jpg"
        cover = ""
        art = f'<article>{head}{cover}{to_html(md)}</article>'
        if meta.get("promo") == "cardnews":
            tail_html = promo() + CTA
        else:
            tail_html = CTA + promo(small=True)
        rel = [m for m in by_cat[k] if m["slug"] != slug][:3]
        related = ""
        if rel:
            related = f'<section class="related"><h2>같이 보면 좋은 자료</h2><ul class="cards">{"".join(card(m) for m in rel)}</ul></section>'
        d = OUT / "posts" / slug; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(f'{meta["title"]} | {NAME}', meta.get("summary", ""), art + tail_html + related, url, "article"), encoding="utf-8")

    # home
    hero = f"""<section class="intro hero"><div class="herotxt"><div class="who"><img src="{SITE}/{AVATAR}" alt="1인사장 캐릭터" width="56" height="56"><span>1인사장<small>@1in.sajang</small></span></div>
<h1>혼자 일하는 사장의<br><em>AI 자료실</em></h1><p>AI로 일 줄이는 법, 인스타 굴리는 법. 직접 해 본 것만 정리해요. 인스타에서 약속한 자료가 여기 쌓여요.</p>
<div class="actions"><a class="btn" href="{INSTA}">인스타 팔로우</a><a class="btn ghost" href="{SITE}/cardnews/">승인만 누르는 카드뉴스 보기</a></div></div><img class="heroimg" src="{SITE}/assets/thumb/hero.jpg" alt="" width="960" height="536"></section>"""
    feat = [by_slug[s] for s in FEATURED if s in by_slug]
    featured = f'<section class="block"><h2 class="sec">처음이라면 이것부터</h2><ul class="cards">{"".join(card(m, True) for m in feat)}</ul></section>'
    secs = ""
    for k, n in SHOWN:
        rows = "".join(f'<li><a href="{SITE}/posts/{m["slug"]}/"><span>{html.escape(m["title"])}</span><time datetime="{m["date"]}">{m["date"][5:].replace("-", ".")}</time></a></li>' for m in by_cat[k][:6])
        secs += (f'<section class="shelf"><div class="sechead"><h2 class="sec">{n}<em>{counts[k]}</em></h2><a class="more" href="{SITE}/category/{k}/">전체 보기 →</a></div>'
                 f'<p class="secdesc">{CAT_DESC[k]}</p><ul class="rows">{rows}</ul></section>')
    home = hero + chips(None, counts, total) + featured + f'<div class="shelves">{secs}</div>' + promo()
    (OUT / "index.html").write_text(page(f"{NAME} 자료실 | AI·인스타 노트", "혼자 일하는 사장의 AI·인스타 노트. 직접 해 본 세팅법과 체크리스트 자료실.", home, f"{SITE}/"), encoding="utf-8")

    # category pages
    for k, n in SHOWN:
        body = (f'<section class="cathead"><h1>{n}</h1><p>{CAT_DESC[k]}</p></section>' + chips(k, counts, total) +
                f'<ul class="cards">{"".join(card(m) for m in by_cat[k])}</ul>' + promo(small=True))
        d = OUT / "category" / k; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(f"{n} | {NAME} 자료실", f"{n} — {CAT_DESC[k]}", body, f"{SITE}/category/{k}/"), encoding="utf-8")

    urls = [f"{SITE}/"] + [f"{SITE}/category/{k}/" for k, _ in SHOWN] + [f'{SITE}/posts/{m["slug"]}/' for m in metas if CAT_SLUG[m["category"]] not in HIDDEN]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    if SITE != OLD_SITE:  # 글 속·손으로 만든 페이지의 옛 주소도 새 주소로
        for f in OUT.rglob("*"):
            if f.is_file() and f.suffix in (".html", ".xml", ".txt", ".css", ".js", ".json"):
                t = f.read_text(encoding="utf-8")
                if OLD_SITE in t: f.write_text(t.replace(OLD_SITE, SITE), encoding="utf-8")
    print(f"built {total} posts -> {OUT} ({SITE})")

if __name__ == "__main__":
    main()
