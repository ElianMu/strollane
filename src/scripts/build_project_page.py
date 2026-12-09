"""Build the course project page for GitHub Pages (https://elianmu.github.io/strollane/project/).

The Markdown in the repository is the source: the root README.md (title, links, next steps) and one README.md per
section folder (a-project-brief/ … l-final-review-materials/). GitHub shows those folders when the repository is
opened; this script joins them into one page at <site>/project/index.html, copies each folder's images and the slide
deck next to it, and turns links to other files in the repository into links to those files on GitHub.

    python3 src/scripts/build_project_page.py --site _site     # needs the `markdown` package

pages.yml runs it after copying the app into _site.
"""
import argparse
import posixpath
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[2]   # the repository root, which holds the section folders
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


SECTION = re.compile(r'^[a-l]-[a-z-]+$')
LINK = re.compile(r'(!?\[[^\]]*\]\()([^)\s]+)(\))')


def _rewrite(text, folder):
    """Point relative links at the published copy (section folders) or at the file on GitHub (everything else)."""
    def fix(m):
        target = m.group(2)
        if re.match(r'^[a-z]+:|^#', target):
            return m.group(0)
        path = posixpath.normpath(posixpath.join(folder, target)) if folder else posixpath.normpath(target)
        if path == '.':
            return m.group(1) + './' + m.group(3)
        top = path.split('/')[0]
        if SECTION.match(top):
            return m.group(1) + path + ('/' if target.endswith('/') else '') + m.group(3)
        return m.group(1) + REPO + path + m.group(3)
    return LINK.sub(fix, text)


def page_markdown():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    head, rest = readme.split('<!-- contents:start -->', 1)
    _, tail = rest.split('<!-- contents:end -->', 1)
    tail = tail.split('\n## Repository', 1)[0]
    parts = [_rewrite(head, '')]
    for folder in sorted(p.name for p in ROOT.iterdir() if p.is_dir() and SECTION.match(p.name)):
        text = (ROOT / folder / 'README.md').read_text(encoding='utf-8')
        text = text.split('<!-- nav -->', 1)[0].rstrip().rstrip('-').rstrip()
        text = re.sub(r'^# ', '## ', text, count=1)
        parts.append('---\n\n' + _rewrite(text, folder))
    parts.append(_rewrite(tail, ''))
    return '\n\n'.join(parts)


def build(site):
    out = Path(site) / 'project'
    out.mkdir(parents=True, exist_ok=True)
    for folder in (p for p in ROOT.iterdir() if p.is_dir() and SECTION.match(p.name)):
        for f in folder.rglob('*'):
            if f.is_file() and f.name != 'README.md':
                dest = out / f.relative_to(ROOT)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dest)
    # The deck's first address, kept working
    (out / 'slides').mkdir(exist_ok=True)
    (out / 'slides' / 'index.html').write_text(
        '<!doctype html><meta charset="utf-8"><title>STROLLANE · NYC — slides</title>'
        '<meta http-equiv="refresh" content="0; url=../l-final-review-materials/STROLLANE-Final.pdf">'
        '<a href="../l-final-review-materials/STROLLANE-Final.pdf">Slides</a>\n', encoding='utf-8')
    body = markdown.markdown(page_markdown(), extensions=['tables', 'sane_lists'])
    body = body.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
    title = 'STROLLANE · NYC — project'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Can a city's public records tell us how a street feels to walk, and can a route planner be honest about what they can't?">
<meta property="og:image" content="a-project-brief/cover.jpg">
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
    (out / 'index.html').write_text(html, encoding='utf-8')
    print('wrote', out / 'index.html')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--site', default='_site', help='the published site folder (default: _site)')
    build(ap.parse_args().site)
