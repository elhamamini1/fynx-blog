"""Run after build-seo.py to check source and published iPhone actions."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
options = "https://fynxnews.com/apps#iphone"
required = {
    "index.html",
    "google-play.html",
    "content/fynx-ecosystem.inc",
    "articles/fynx-ecosystem.html",
}
found = set()
errors = []
for path in sorted(root.rglob("*")):
    if path.suffix not in {".html", ".inc", ".js", ".json", ".xml"}:
        continue
    name = path.relative_to(root).as_posix()
    text = path.read_text()
    if re.search(r"apps\.apple\.com|itunes\.apple\.com|apple-itunes-app|itms-apps:|installUrl|download FYNX", text, re.I):
        errors.append(f"{name} bypasses the owned iPhone availability page")
    if f'href="{options}"' in text:
        found.add(name)

for name in sorted(required - found):
    errors.append(f"{name} needs a link to {options}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"PASS: iPhone options on all required blog pages and their source fragments ({len(found)} files)")
