"""Render the seven published Markdown studies with Pandoc 3 and Python 3.10+."""
import argparse
from html import escape
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "case-studies"
COLLECTION = STUDIES / "2026-breach-investigations"
REPORT = COLLECTION / "2026-breach-review.pdf"
REPOSITORY = "https://github.com/IRsoctierDT/ivan-rozenblad-cybersecurity-portfolio"


def render(folder):
    root = "../" * len(folder.relative_to(ROOT).parts)
    report = root + REPORT.relative_to(ROOT).as_posix()
    github = f"{REPOSITORY}/tree/main/{folder.relative_to(ROOT).as_posix()}"
    index = f"{REPOSITORY}/tree/main/{COLLECTION.relative_to(ROOT).as_posix()}"
    markdown = (folder / "README.md").read_text(encoding="utf-8")
    heading, metadata, body = markdown.split("\n\n", 2)
    company, topic = escape(heading.removeprefix("# ")).split(" — ", 1)
    label, author = map(escape, metadata.replace("**", "").split("<br>\n", 1))

    # The website uses the same relative evidence paths as each source README.
    # Send the collection link to GitHub, where its Markdown is rendered.
    method = "../README.md" if folder.parent == COLLECTION else f"../{COLLECTION.name}/README.md"
    body = body.replace(f"]({method})", f"]({index})")
    content = subprocess.run(
        ["pandoc", "--from=gfm", "--to=html5", "--section-divs", "--wrap=none", "--no-highlight"],
        input=body, capture_output=True, check=True, encoding="utf-8",
    ).stdout
    content = content.replace('id="incident-timeline--2026"', 'id="timeline"')
    content = content.replace("<th>", '<th scope="col">')
    # Keep the wide filing comparison accessible to keyboard and touch users.
    content = re.sub(
        r'<table>(?=[^<]*<thead>\s*<tr[^>]*>\s*<th[^>]*>State</th>).*?</table>',
        r'<div class="filings" role="region" aria-label="State filing comparison" tabindex="0">\n\g<0>\n</div>',
        content, flags=re.DOTALL,
    )
    return f"""<!DOCTYPE html>
<!-- Generated from README.md by _tools/render_breach_studies.py -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{company} · Security Labs · Ivan Rozenblad</title>
  <meta name="description" content="{company} — {topic}. A 2026 incident response case study based on public evidence.">
  <link rel="icon" type="image/svg+xml" href="{root}assets/img/favicon.svg">
  <link rel="stylesheet" href="{root}assets/css/styles.css">
  <link rel="stylesheet" href="{root}assets/css/study.css">
</head>
<body>
  <a class="skip" href="#main">Skip to case study</a>
  <header class="site-header">
    <nav class="wrap nav" aria-label="Portfolio">
      <a class="brand" href="{root}#security-labs">
        <img src="{root}assets/img/favicon.svg" width="28" height="28" alt="">Security Labs
      </a>
      <a class="btn btn-ghost" href="{report}" type="application/pdf">Full report (PDF)</a>
    </nav>
  </header>
  <main class="wrap study" id="main">
    <header>
      <p class="study-label">{label}</p>
      <h1>{company}</h1>
      <p class="study-title">{topic}</p>
      <p class="study-author">{author}</p>
      <nav class="study-nav" aria-label="In this study">
        <a href="#timeline">Timeline</a>
        <a href="#incident-response">Response</a>
        <a href="#lab-result">Lab result</a>
        <a href="#evidence-key">Sources</a>
      </nav>
    </header>
{content.rstrip()}
  </main>
  <footer class="wrap study-nav">
    <a href="{root}#security-labs">← All seven case studies</a>
    <a href="{github}">View on GitHub</a>
    <a href="{report}" type="application/pdf">Full report (PDF, 20 pages)</a>
  </footer>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report stale pages without writing them.")
    args = parser.parse_args()
    folders = [STUDIES / "1password-2026", *(src.parent for src in sorted(COLLECTION.glob("*/README.md")))]
    for folder in folders:
        output = folder / "index.html"
        page = render(folder)
        if args.check:
            if not output.exists() or output.read_text(encoding="utf-8") != page:
                raise SystemExit(f"Regenerate {output.relative_to(ROOT)}")
        else:
            output.write_text(page, encoding="utf-8")
    print(f"{len(folders)} case study pages {'checked' if args.check else 'rendered'}.")


if __name__ == "__main__":
    main()
