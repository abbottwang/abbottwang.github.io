#!/usr/bin/env python3
"""把 resume.md 构建成静态网页 _site/index.html。

依赖：pip install markdown
用法：python build.py
"""
import html
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site" / "index.html"

STYLE = """
:root {
  --bg: #eef2f4;
  --surface: #ffffff;
  --fg: #17222b;
  --muted: #5b6a75;
  --accent: #0d5c66;
  --accent-soft: #e2f0f1;
  --rule: #d7e0e4;
  --font-display: "Songti SC", "STSong", "Noto Serif SC", Georgia, serif;
  --font-body: -apple-system, "PingFang SC", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "SF Mono", ui-monospace, Menlo, Consolas, monospace;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #12181c;
    --surface: #1a2329;
    --fg: #edf2f4;
    --muted: #9fb0bb;
    --accent: #71c7cf;
    --accent-soft: #1f3438;
    --rule: #2e3b43;
    color-scheme: dark;
  }
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--fg);
  font-family: var(--font-body);
  line-height: 1.75;
  padding: 40px max(16px, env(safe-area-inset-left, 0px)) 56px max(16px, env(safe-area-inset-right, 0px));
}
.page {
  max-width: 880px;
  margin: 0 auto;
  background: var(--surface);
  border: 1px solid var(--rule);
  border-radius: 8px;
  padding: clamp(24px, 5vw, 56px);
}
.hero {
  border-bottom: 2px solid var(--accent);
  padding-bottom: 28px;
  margin-bottom: 8px;
}
.hero-top {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 8px 18px;
}
h1 {
  margin: 0;
  font-family: var(--font-display);
  font-size: clamp(34px, 8vw, 46px);
  line-height: 1.1;
  letter-spacing: 0.04em;
  font-weight: 700;
}
.role {
  color: var(--accent);
  font-size: clamp(15px, 3.4vw, 18px);
  font-weight: 600;
}
.hero-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 10px;
  margin-top: 16px;
  padding: 0;
  list-style: none;
}
.hero-meta li {
  background: var(--accent-soft);
  color: var(--accent);
  border-radius: 4px;
  padding: 3px 10px;
  font-size: 14px;
  line-height: 1.6;
}
.contact {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 22px;
  margin-top: 16px;
  font-size: 15px;
}
.contact a {
  color: var(--fg);
  text-decoration: none;
  border-bottom: 1px solid var(--rule);
}
.contact a:hover { color: var(--accent); border-color: var(--accent); }
.contact .k { color: var(--muted); margin-right: 6px; }
.section {
  display: grid;
  grid-template-columns: 128px 1fr;
  gap: 28px;
  padding-top: 30px;
  border-top: 1px solid var(--rule);
}
.hero + .section { border-top: 0; }
.section h2 {
  margin: 0;
  font-family: var(--font-display);
  font-size: 19px;
  letter-spacing: 0.12em;
  color: var(--accent);
  line-height: 1.6;
  font-weight: 700;
}
.section-body { min-width: 0; }
.section-body > :first-child { margin-top: 0; }
.section-body > :last-child { margin-bottom: 0; }
.section-body h3 {
  margin: 0;
  font-size: 17px;
  line-height: 1.5;
  font-weight: 600;
}
.section-body h3 + p.date {
  margin: 4px 0 10px;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 13px;
  letter-spacing: 0.02em;
}
.section-body h3 + p.date + h3,
.section-body p.date + h3 { margin-top: 22px; }
.section-body p { margin: 0 0 12px; }
.section-body h3 + p.date + p { margin-top: 0; }
.section-body p + h3 { margin-top: 22px; }
.section-body ul { margin: 0; padding-left: 1.15em; }
.section-body li { margin-bottom: 8px; }
.section-body li:last-child { margin-bottom: 0; }
.section-body strong { color: var(--accent); font-weight: 600; }
.section-body code {
  font-family: var(--font-mono);
  font-size: 0.92em;
  background: var(--accent-soft);
  color: var(--accent);
  padding: 1px 5px;
  border-radius: 3px;
}
footer.note {
  margin-top: 30px;
  padding-top: 14px;
  border-top: 1px solid var(--rule);
  color: var(--muted);
  font-size: 12px;
  text-align: right;
}
@media (max-width: 640px) {
  body { padding: 16px max(12px, env(safe-area-inset-left, 0px)) 32px max(12px, env(safe-area-inset-right, 0px)); }
  .page { border-radius: 6px; padding: 24px 18px; }
  .section { grid-template-columns: 1fr; gap: 10px; padding-top: 24px; }
  .section h2 { font-size: 17px; }
}
@media print {
  body { background: #fff; padding: 0; font-size: 12px; line-height: 1.6; }
  .page { border: 0; border-radius: 0; padding: 0; max-width: none; background: #fff; }
  :root { --bg: #fff; --surface: #fff; --fg: #111; --muted: #555; --accent: #0d5c66; --accent-soft: #eef4f5; --rule: #ccc; }
  .section { break-inside: avoid; padding-top: 18px; }
  .section-body h3 { break-after: avoid; }
  footer.note { display: none; }
}
"""


def parse_front_matter(text: str):
    if not text.startswith("---"):
        return {}, text
    _, fm, body = text.split("---", 2)
    meta = {}
    for line in fm.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, body.strip()


def render_body(body: str) -> str:
    md = markdown.Markdown(extensions=["extra", "sane_lists"])
    rendered = md.convert(body)
    # 单独的 code 段落是日期，转成 .date 段落
    rendered = re.sub(
        r"<p><code>([^<]+)</code></p>",
        r'<p class="date">\1</p>',
        rendered,
    )
    # 按 h2 切分为 section
    parts = re.split(r"(<h2>(.*?)</h2>)", rendered)
    # parts: [lead, full_h2_1, title_1, content_1, full_h2_2, title_2, content_2, ...]
    sections = []
    if parts[0].strip():
        sections.append(f'<div class="section-body">{parts[0]}</div>')
    for i in range(1, len(parts), 3):
        title = parts[i + 1]
        content = parts[i + 2]
        sections.append(
            f'<section class="section"><h2>{title}</h2>'
            f'<div class="section-body">{content}</div></section>'
        )
    return "\n".join(sections)


def build() -> None:
    meta, body = parse_front_matter((ROOT / "resume.md").read_text(encoding="utf-8"))
    name = html.escape(meta.get("name", "简历"))
    role = html.escape(meta.get("role", ""))
    meta_items = []
    for key, label in [
        ("experience", ""),
        ("intent", "求职意向："),
        ("salary", "期望薪资："),
        ("city", "期望城市："),
    ]:
        if meta.get(key):
            meta_items.append(f"<li>{label}{html.escape(meta[key])}</li>")
    contact = []
    if meta.get("phone"):
        p = html.escape(meta["phone"])
        contact.append(f'<span><span class="k">电话</span><a href="tel:{p}">{p}</a></span>')
    if meta.get("email"):
        e = html.escape(meta["email"])
        contact.append(f'<span><span class="k">邮箱</span><a href="mailto:{e}">{e}</a></span>')
    if meta.get("wechat"):
        w = html.escape(meta["wechat"])
        contact.append(f'<span><span class="k">微信</span>{w}</span>')

    page = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{name} · 简历</title>
<meta name="description" content="{name}的个人简历">
<style>{STYLE}</style>
</head>
<body>
<main class="page">
  <header class="hero">
    <div class="hero-top">
      <h1>{name}</h1>
      <span class="role">{role}</span>
    </div>
    <ul class="hero-meta">{''.join(meta_items)}</ul>
    <div class="contact">{''.join(contact)}</div>
  </header>
{render_body(body)}
  <footer class="note">更新于 {html.escape(meta.get("updated", ""))}</footer>
</main>
</body>
</html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"Built {OUT}")


if __name__ == "__main__":
    try:
        build()
    except ModuleNotFoundError as e:
        print(f"缺少依赖：{e.name}，请先执行 pip install markdown", file=sys.stderr)
        sys.exit(1)
