"""Build project/index.html (the course project page on GitHub Pages) from project/README.md.

The Markdown file is the source: GitHub renders it in the repository, and this script turns the same text into the
page served at https://elianmu.github.io/strollane/project/. Links to other Markdown files in the repository
(``../METHODOLOGY.md``) become links to those files on GitHub, since Pages serves them as plain text.

    python3 scripts/build_project_page.py        # needs the `markdown` package
"""
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'project' / 'README.md'
OUT = ROOT / 'project' / 'index.html'
REPO = 'https://github.com/ElianMu/strollane/blob/main/'

STYLE = """
:root { --ink: #1e1e1e; --ink2: #4a4a4a; --muted: #8a8a8a; --line: #e6e6e6; --hi: #c8e64a; --hi-ink: #5e7810; --bg: #fff; --soft: #f6f6f3; }
@media (prefers-color-scheme: dark) { :root { --ink: #ececec; --ink2: #c4c4c4; --muted: #8f8f8f; --line: #333; --bg: #141414; --soft: #1d1d1d; --hi-ink: #c8e64a; } img { background: #fff; } }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 17px/1.6 Inter, -apple-system, Helvetica, Arial, sans-serif; -webkit-font-smoothing: antialiased; }
main { max-width: 880px; margin: 0 auto; padding: 40px 20px 96px; }
h1 { font-size: clamp(34px, 6vw, 52px); line-height: 1.05; letter-spacing: -.03em; margin: 0 0 24px; }
h2 { font-size: 26px; letter-spacing: -.015em; margin: 64px 0 14px; line-height: 1.2; }
h3 { font-size: 19px; margin: 36px 0 8px; }
p, li { color: var(--ink2); }
strong { color: var(--ink); }
a { color: var(--ink); text-decoration-color: var(--hi); text-decoration-thickness: 3px; text-underline-offset: 3px; }
img { max-width: 100%; height: auto; display: block; border-radius: 10px; margin: 18px 0; }
hr { border: 0; border-top: 1px solid var(--line); margin: 48px 0 0; }
blockquote { margin: 18px 0; padding: 10px 16px; background: var(--soft); border-left: 4px solid var(--hi); border-radius: 6px; }
blockquote p { margin: 0; font-size: 15px; }
h2 + p strong:only-child { font-size: 22px; line-height: 1.35; color: var(--ink); }
.table { overflow-x: auto; margin: 16px 0; }
table { border-collapse: collapse; width: 100%; font-size: 14.5px; }
th, td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--line); }
th { color: var(--muted); font-weight: 600; font-size: 13px; }
td { color: var(--ink2); }
code { font-size: .88em; background: var(--soft); padding: 1px 5px; border-radius: 4px; overflow-wrap: anywhere; }
ol li, ul li { margin: 4px 0; }
"""


def build():
    text = SRC.read_text(encoding='utf-8')
    text = re.sub(r'\]\(\.\./([^)]+)\)', lambda m: f']({REPO}{m.group(1)})', text)
    body = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    body = body.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
    title = 'STROLLANE · NYC — project'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Can a city's public records tell us how a street feels to walk, and can a route planner be honest about what they can't?">
<meta property="og:image" content="img/cover.jpg">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{STYLE}</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""
    OUT.write_text(html, encoding='utf-8')
    print('wrote', OUT.relative_to(ROOT))


if __name__ == '__main__':
    build()
