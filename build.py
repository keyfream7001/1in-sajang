#!/usr/bin/env python3
"""1인사장 자료실 빌더: content/posts/*.md → posts/<slug>/index.html, index.html, sitemap.xml

사용: pip install markdown && python3 build.py
글 머리(front matter): title, date(YYYY-MM-DD), slug(영문), summary, insta(연결된 인스타 게시물 제목, 선택)
"""
import pathlib, re, html, datetime
import markdown

SITE = "https://keyfream7001.github.io/1in-sajang"
NAME = "1인사장"
INSTA = "https://www.instagram.com/1in.sajang/"
ROOT = pathlib.Path(__file__).parent
AVATAR = "assets/avatar.jpg"

CSS = ""  # styles live in assets/site.css

def page(title, desc, body, url, og_type="website"):
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{AVATAR}">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{SITE}/assets/site.css?v=4">
<!-- AdSense 승인 후 여기에 스크립트 추가 -->
</head>
<body>
<header><div class="bar">
<a class="brand" href="{SITE}/"><img src="{SITE}/{AVATAR}" alt=""><span>{NAME}<small>1인 사업·부업 노트</small></span></a>
<a class="follow" href="{INSTA}">인스타 팔로우</a>
</div></header>
<main>
{body}
</main>
<footer>© {datetime.date.today().year} {NAME} · <a href="{INSTA}">@1in.sajang</a> · <a href="{SITE}/privacy/">개인정보처리방침</a> · 이 사이트의 자료는 일반 정보이며 세무·법률 자문이 아닙니다.</footer>
<script src="{SITE}/assets/copy.js?v=2"></script>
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

CTA = f"""<div class="cta"><img src="{SITE}/{AVATAR}" alt="">
<div><b>AI로 일 줄이는 법</b>을 릴스·카드뉴스로 올려요. 직접 해 본 것만요.<br>게시물에 <b>아무 댓글</b>이나 남기면 이런 정리본을 DM으로 보내드려요.<br>
<a href="{INSTA}">@1in.sajang 팔로우하기</a></div></div>"""

def main():
    posts = []
    for p in sorted((ROOT / "content/posts").glob("*.md")):
        meta, md = parse(p)
        slug = meta["slug"]; url = f"{SITE}/posts/{slug}/"
        body_html = to_html(md)
        insta = f' · 인스타 「{html.escape(meta["insta"])}」 자료' if meta.get("insta") else ""
        body = f'<article><h1>{html.escape(meta["title"])}</h1><div class="meta"><time datetime="{meta["date"]}">{meta["date"]}</time>{insta}</div>{body_html}</article>{CTA}'
        d = ROOT / "posts" / slug; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(f'{meta["title"]} | {NAME}', meta.get("summary", ""), body, url, "article"), encoding="utf-8")
        posts.append((meta, url))
    posts.sort(key=lambda x: x[0]["date"], reverse=True)
    items = "".join(f'<li><a href="{u}"><time>{m["date"]}</time><h3>{html.escape(m["title"])}</h3><p>{html.escape(m.get("summary",""))}</p></a></li>' for m, u in posts)
    home = f"""<section class="hero"><div class="eyebrow">1IN SAJANG ARCHIVE</div><h1>{NAME} <span>자료실</span></h1><p>7년째 혼자 사업하는 사장의 돈·일 노트입니다. 인스타그램 카드뉴스에서 약속한 정리본이 여기에 쌓여요.</p></section>
<ul class="cards">{items}</ul>{CTA}"""
    (ROOT / "index.html").write_text(page(f"{NAME} 자료실 | 1인 사업·부업 노트", "7년째 혼자 사업하는 사장의 돈·일 노트. 체크리스트와 템플릿 자료실.", home, f"{SITE}/"), encoding="utf-8")
    urls = [f"{SITE}/"] + [u for _, u in posts]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"built {len(posts)} posts")

if __name__ == "__main__":
    main()
