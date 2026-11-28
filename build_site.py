# -*- coding: utf-8 -*-
"""빌드: md 11개 → GitHub Pages용 정적 HTML 사이트 + 통합 1페이지"""
import os
import re
import markdown

BASE = os.path.dirname(os.path.abspath(__file__))
TITLE = "게만아 공개 자료 정리"

SLUG = {
    "00_README.md": "index.html",
    "01_전략카탈로그_110.md": "01-catalog.html",
    "02_슈퍼이동평균_자산배분.md": "02-super-ma.html",
    "03_코인_더블이동평균.md": "03-coin-double-ma.html",
    "04_무료Starter_코드구조.md": "04-free-starter.html",
    "05_실계좌_운용전략.md": "05-live-strategies.html",
    "06_공개학술전략_정리.md": "06-academic-strategies.html",
    "07_가격_전달_구매경로.md": "07-pricing.html",
    "08_유튜브_콘텐츠목록.md": "08-youtube.html",
    "09_출처_URL.md": "09-sources.html",
    "10_실측_검증기록.md": "10-verification.html",
}

CSS = """
:root { --fg:#1f2937; --muted:#6b7280; --line:#e5e7eb; --accent:#2563eb; }
* { box-sizing: border-box; }
body { margin:0; background:#f9fafb; color:var(--fg);
  font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",
  "Noto Sans KR",sans-serif; line-height:1.75; font-size:16px; }
.wrap { max-width:900px; margin:0 auto; padding:32px 20px 80px; }
nav { position:sticky; top:0; background:rgba(255,255,255,.95); backdrop-filter:blur(8px);
  border-bottom:1px solid var(--line); padding:10px 20px; font-size:14px; z-index:10; }
nav a { color:var(--muted); text-decoration:none; margin-right:14px; white-space:nowrap; }
nav a:hover { color:var(--accent); }
article { background:#fff; border:1px solid var(--line); border-radius:12px;
  padding:36px 40px; margin-top:24px; box-shadow:0 1px 3px rgba(0,0,0,.04); }
h1 { font-size:27px; line-height:1.35; margin:0 0 20px; padding-bottom:14px;
  border-bottom:2px solid var(--fg); }
h2 { font-size:21px; margin:36px 0 14px; padding-top:8px; }
h3 { font-size:17px; margin:26px 0 10px; color:#111827; }
p { margin:12px 0; }
ul,ol { padding-left:24px; margin:12px 0; }
li { margin:6px 0; }
a { color:var(--accent); text-decoration:none; word-break:break-all; }
a:hover { text-decoration:underline; }
table { border-collapse:collapse; width:100%; margin:18px 0; font-size:14px;
  display:block; overflow-x:auto; }
th,td { border:1px solid var(--line); padding:8px 10px; text-align:left;
  vertical-align:top; }
th { background:#f3f4f6; font-weight:600; white-space:nowrap; }
tr:nth-child(even) td { background:#fafafa; }
code { background:#f3f4f6; padding:2px 5px; border-radius:4px;
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:13.5px; }
pre { background:#111827; color:#e5e7eb; padding:16px 18px; border-radius:8px;
  overflow-x:auto; font-size:13.5px; line-height:1.6; }
pre code { background:none; color:inherit; padding:0; }
blockquote { margin:16px 0; padding:12px 18px; background:#eff6ff;
  border-left:4px solid var(--accent); border-radius:0 8px 8px 0; color:#1e3a8a; }
blockquote p { margin:6px 0; }
hr { border:none; border-top:1px solid var(--line); margin:32px 0; }
.footer { color:var(--muted); font-size:13px; text-align:center; margin-top:32px; }
"""

NAV = ('<nav><a href="index.html">목차</a>'
       '<a href="all.html">전체 1페이지</a>'
       '<a href="01-catalog.html">카탈로그</a>'
       '<a href="02-super-ma.html">슈퍼이동평균</a>'
       '<a href="03-coin-double-ma.html">코인더블이평</a>'
       '<a href="10-verification.html">실측검증</a></nav>')


def page(title, body, with_nav=True):
    return ("<!DOCTYPE html><html lang=\"ko\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<title>%s</title><style>%s</style></head><body>%s"
            "<div class=\"wrap\"><article>%s</article>"
            "<div class=\"footer\">게만아 공개 자료 정리 · 2026-11-28 · 학습 기록</div>"
            "</div></body></html>") % (title, CSS, NAV if with_nav else "", body)


def build():
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    files = [f for f in SLUG if os.path.exists(os.path.join(BASE, f))]
    files.sort()

    made = []
    for f in files:
        raw = open(os.path.join(BASE, f), encoding="utf-8").read()
        md.reset()
        html = md.convert(raw)
        out = SLUG[f]
        title = raw.splitlines()[0].lstrip("# ").strip() or TITLE
        with open(os.path.join(BASE, out), "w", encoding="utf-8") as fh:
            fh.write(page(title, html))
        made.append(out)

    # 통합 1페이지
    parts = []
    for f in files:
        raw = open(os.path.join(BASE, f), encoding="utf-8").read()
        md.reset()
        parts.append(md.convert(raw))
    allhtml = "<hr>".join(parts)
    with open(os.path.join(BASE, "all.html"), "w", encoding="utf-8") as fh:
        fh.write(page("게만아 공개 자료 정리 (전체)", allhtml))
    made.append("all.html")

    # 목차(index.html)에 문서 링크 추가
    idx_path = os.path.join(BASE, "index.html")
    s = open(idx_path, encoding="utf-8").read()
    links = ["<h2>문서 링크</h2>", "<ul>"]
    for f in files:
        name = f.replace(".md", "")
        links.append("<li><a href=\"%s\">%s</a></li>" % (SLUG[f], name))
    links.append("<li><a href=\"all.html\"><b>전체 1페이지 (NotebookLM 단일 소스용)</b></a></li>")
    links.append("</ul>")
    s = s.replace("</article>", "".join(links) + "</article>")
    open(idx_path, "w", encoding="utf-8").write(s)

    print("  생성:", ", ".join(made))
    return made


if __name__ == "__main__":
    build()
