"""Check local HTML links against files staged for the static GitHub Pages site."""
from html.parser import HTMLParser
from pathlib import Path
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                url = urlsplit(value)
                if url.path and not url.scheme and not url.netloc:
                    self.paths.append((self.getpos()[0], unquote(url.path)))


def main():
    listing = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
    tracked = {ROOT / name for name in listing.split("\0") if name}
    pages = sorted(path for path in tracked if path.suffix == ".html")
    errors = []
    for page in pages:
        links = Links()
        links.feed(page.read_text(encoding="utf-8"))
        for line, path in links.paths:
            target = (page.parent / path).resolve()
            # Local servers may list the folder, but Pages needs a published index.
            if path.endswith("/") or target.is_dir():
                target /= "index.html"
            if target not in tracked or not target.is_file():
                errors.append(f"{page.relative_to(ROOT)}:{line} missing {path}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Local links checked across {len(pages)} HTML pages.")


if __name__ == "__main__":
    main()
