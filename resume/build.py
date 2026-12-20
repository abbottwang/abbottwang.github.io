#!/usr/bin/env python3
"""把 resume.md 构建成静态网页 _site/index.html。

依赖：pip install -r requirements.txt
用法：python build.py
"""
import html
import re
import sys
from datetime import date
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site" / "index.html"

STYLE = """
:root {
  --bg-top: #dfeafb;
  --bg-mid: #f1ecf4;
  --bg-bottom: #fbece1;
  --surface: #fffdfa;
  --ink: #332b24;
  --muted: #8a8175;
  --accent: #9a5b3c;
  --accent-strong: #7c4429;
  --accent-soft: #f5ece3;
  --on-accent: #fffdfa;
  --rule: #e4ddd2;
  --rule-soft: #efe9df;
  --frame-outer: #cfc6b8;
  --frame-inner: #ddd6c9;
  --font-display: "Songti SC", "STSong", "Noto Serif SC", Georgia, serif;
  --font-body: -apple-system, "PingFang SC", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "SF Mono", ui-monospace, Menlo, Consolas, monospace;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg-top: #1a2230;
    --bg-mid: #1d1b20;
    --bg-bottom: #241e19;
    --surface: #24211e;
    --ink: #f1ece3;
    --muted: #a79e92;
    --accent: #d9926f;
    --accent-strong: #eab08f;
    --accent-soft: #332a23;
    --on-accent: #231a14;
    --rule: #35302a;
    --rule-soft: #2d2823;
    --frame-outer: #3d372f;
    --frame-inner: #322d27;
    color-scheme: dark;
  }
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  min-height: 100vh;
  background: linear-gradient(180deg, var(--bg-top) 0%, var(--bg-mid) 55%, var(--bg-bottom) 100%);
  background-attachment: fixed;
  color: var(--ink);
  font-family: var(--font-body);
  font-size: 16px;
  line-height: 1.8;
  padding: 44px max(16px, env(safe-area-inset-left, 0px)) 64px max(16px, env(safe-area-inset-right, 0px));
}
.page {
  position: relative;
  max-width: 900px;
  margin: 0 auto;
  background: var(--surface);
  border: 1px solid var(--frame-outer);
  box-shadow: 0 18px 45px -30px rgba(51, 43, 36, 0.45);
  padding: clamp(28px, 5vw, 58px) clamp(22px, 5vw, 62px) clamp(24px, 4vw, 44px);
}
.page::before {
  content: "";
  position: absolute;
  inset: 10px;
  border: 1px solid var(--frame-inner);
  pointer-events: none;
}
.page > * { position: relative; }
.hero {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 22px 40px;
  padding-bottom: 28px;
  border-bottom: 1px solid var(--rule);
}
.hero-main { min-width: 0; }
.hero-top {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 6px 16px;
}
h1 {
  margin: 0;
  font-family: var(--font-display);
  font-size: clamp(36px, 8vw, 48px);
  line-height: 1.15;
  letter-spacing: 0.06em;
  font-weight: 700;
}
.role {
  color: var(--muted);
  font-family: var(--font-display);
  font-size: clamp(15px, 3.2vw, 18px);
  font-weight: 400;
  letter-spacing: 0.06em;
}
.hero-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 18px 0 0;
  padding: 0;
  list-style: none;
}
.hero-meta li {
  background: var(--accent-soft);
  color: var(--accent-strong);
  border-radius: 3px;
  padding: 3px 11px;
  font-size: 13.5px;
  line-height: 1.65;
  white-space: nowrap;
}
.hero-meta li.exp {
  background: var(--accent);
  color: var(--on-accent);
  font-weight: 600;
}
.contact {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 14.5px;
  min-width: 0;
}
.contact .row {
  display: flex;
  align-items: baseline;
  gap: 10px;
  white-space: nowrap;
}
.contact .k {
  color: var(--muted);
  font-size: 12px;
  letter-spacing: 0.12em;
  flex: 0 0 auto;
}
.contact a {
  color: var(--ink);
  text-decoration: none;
  border-bottom: 1px solid var(--rule);
  transition: color .15s, border-color .15s;
}
.contact a:hover { color: var(--accent); border-color: var(--accent); }
.section {
  display: grid;
  grid-template-columns: 132px minmax(0, 1fr);
  gap: 12px 30px;
  padding-top: 30px;
  margin-top: 30px;
  border-top: 1px solid var(--rule-soft);
}
.section:first-of-type { margin-top: 8px; border-top: 0; }
.section h2 {
  margin: 0;
  padding-top: 2px;
  font-family: var(--font-display);
  font-size: 18px;
  letter-spacing: 0.14em;
  color: var(--accent);
  line-height: 1.7;
  font-weight: 700;
  display: flex;
  align-items: baseline;
  gap: 9px;
}
.section h2::before {
  content: "";
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--accent);
  flex: 0 0 auto;
}
.section-body { min-width: 0; }
.section-body > :first-child { margin-top: 0; }
.section-body > :last-child { margin-bottom: 0; }
.entry-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 2px 16px;
  border-left: 2px solid var(--frame-outer);
  padding-left: 13px;
}
.entry-head h3 {
  margin: 0;
  font-family: var(--font-display);
  font-size: 17px;
  line-height: 1.55;
  font-weight: 700;
  min-width: 0;
}
.entry-head .date {
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 12.5px;
  letter-spacing: 0.02em;
  white-space: nowrap;
}
.entry-head + p { margin: 10px 0 0; }
.section-body p { margin: 0 0 12px; }
.section-body p + .entry-head { margin-top: 26px; }
.section-body .entry-head + p + .entry-head,
.section-body p + p + .entry-head { margin-top: 26px; }
.section-body ul {
  margin: 4px 0 0;
  padding-left: 0;
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 9px;
}
.section-body li {
  position: relative;
  padding-left: 16px;
}
.section-body li::before {
  content: "";
  position: absolute;
  left: 2px;
  top: 0.78em;
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: var(--accent);
  opacity: 0.65;
}
.section-body strong {
  color: var(--accent-strong);
  font-weight: 600;
}
footer.note {
  margin-top: 30px;
  padding-top: 14px;
  border-top: 1px solid var(--rule-soft);
  color: var(--muted);
  font-size: 12px;
  text-align: right;
}
@media (max-width: 640px) {
  body { padding: 14px max(10px, env(safe-area-inset-left, 0px)) 30px max(10px, env(safe-area-inset-right, 0px)); font-size: 15.5px; }
  .page { padding: 26px 20px 22px; }
  .page::before { inset: 7px; }
  .hero { gap: 18px; padding-bottom: 22px; }
  .contact { width: 100%; }
  .contact .row { white-space: normal; flex-wrap: wrap; }
  .section { grid-template-columns: 1fr; gap: 8px; padding-top: 24px; margin-top: 24px; }
  .section h2 { font-size: 16.5px; }
  .hero-meta li { font-size: 13px; }
  .entry-head h3 { font-size: 16px; }
}
@media print {
  body { background: #fff; padding: 0; font-size: 12px; line-height: 1.62; }
  .page { border: 0; box-shadow: none; padding: 0; max-width: none; background: #fff; }
  .page::before { display: none; }
  :root { --bg-top: #fff; --bg-mid: #fff; --bg-bottom: #fff; --surface: #fff; --ink: #111; --muted: #555; --accent: #7c4429; --accent-strong: #7c4429; --accent-soft: #f3ece4; --rule: #ccc; --rule-soft: #e4e4e4; --frame-outer: #ccc; }
  .hero { padding-bottom: 14px; }
  .section { break-inside: avoid; padding-top: 16px; margin-top: 16px; }
  .entry-head { break-after: avoid; }
  .section-body p + .entry-head { margin-top: 16px; }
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


def experience_months(career_start: str, today: date | None = None) -> int:
    today = today or date.today()
    year, month = (int(x) for x in career_start.split("-")[:2])
    months = (today.year - year) * 12 + (today.month - month)
    return max(months, 0)


def experience_text(months: int) -> str:
    years, rest = divmod(months, 12)
    parts = []
    if years:
        parts.append(f"{years} 年")
    if rest:
        parts.append(f"{rest} 个月")
    if not parts:
        return "不足 1 个月经验"
    return " ".join(parts) + "经验"


def render_body(body: str) -> str:
    md = markdown.Markdown(extensions=["extra", "sane_lists"])
    rendered = md.convert(body)
    # 单独的 code 段落是日期，转成 .date
    rendered = re.sub(
        r"<p><code>([^<]+)</code></p>",
        r'<p class="date">\1</p>',
        rendered,
    )
    # 标题 + 日期合并为一行（标题左、日期右）
    rendered = re.sub(
        r"<h3>(.*?)</h3>\s*<p class=\"date\">(.*?)</p>",
        r'<div class="entry-head"><h3>\1</h3><span class="date">\2</span></div>',
        rendered,
    )
    # 按 h2 切分为 section
    parts = re.split(r"(<h2>(.*?)</h2>)", rendered)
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
    career_start = meta.get("career_start", "2023-07")
    exp_text = experience_text(experience_months(career_start))

    meta_items = [f'<li class="exp"><span id="exp-text" data-start="{html.escape(career_start)}">{exp_text}</span></li>']
    for key, label in [
        ("intent", "求职意向："),
        ("salary", "期望薪资："),
        ("city", "期望城市："),
    ]:
        if meta.get(key):
            meta_items.append(f"<li>{label}{html.escape(meta[key])}</li>")

    contact = []
    if meta.get("phone"):
        p = html.escape(meta["phone"])
        contact.append(f'<span class="row"><span class="k">电话</span><a href="tel:{p}">{p}</a></span>')
    if meta.get("email"):
        e = html.escape(meta["email"])
        contact.append(f'<span class="row"><span class="k">邮箱</span><a href="mailto:{e}">{e}</a></span>')
    if meta.get("wechat"):
        w = html.escape(meta["wechat"])
        contact.append(f'<span class="row"><span class="k">微信</span>{w}</span>')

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
    <div class="hero-main">
      <div class="hero-top">
        <h1>{name}</h1>
        <span class="role">{role}</span>
      </div>
      <ul class="hero-meta">{''.join(meta_items)}</ul>
    </div>
    <div class="contact">{''.join(contact)}</div>
  </header>
{render_body(body)}
  <footer class="note">更新于 {html.escape(meta.get("updated", ""))}</footer>
</main>
<script>
(function () {{
  var el = document.getElementById("exp-text");
  if (!el) return;
  var start = (el.dataset.start || "2023-07").split("-");
  var sy = parseInt(start[0], 10), sm = parseInt(start[1], 10);
  var now = new Date();
  var months = Math.max((now.getFullYear() - sy) * 12 + (now.getMonth() + 1 - sm), 0);
  var years = Math.floor(months / 12), rest = months % 12;
  var parts = [];
  if (years) parts.push(years + " 年");
  if (rest) parts.push(rest + " 个月");
  el.textContent = parts.length ? parts.join(" ") + "经验" : "不足 1 个月经验";
}})();
</script>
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
        print(f"缺少依赖：{e.name}，请先执行 pip install -r requirements.txt", file=sys.stderr)
        sys.exit(1)
