import os
import shutil
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "build"
API_BASE = os.environ.get("API_BASE", "").rstrip("/")

parsed_api_base = urlparse(API_BASE)
if parsed_api_base.scheme != "https" or not parsed_api_base.netloc or not parsed_api_base.path.endswith("/api"):
    raise SystemExit("Set API_BASE to the public HTTPS backend URL ending in /api.")

if OUTPUT.exists():
    shutil.rmtree(OUTPUT)
OUTPUT.mkdir()

for item in ROOT.iterdir():
    if item.name in {"build", "build_render.py", ".env", ".git", "__pycache__"}:
        continue
    destination = OUTPUT / item.name
    if item.is_dir():
        shutil.copytree(
            item,
            destination,
            ignore=shutil.ignore_patterns(".env", ".git", "__pycache__", "*.pyc"),
        )
    else:
        shutil.copy2(item, destination)

main_dir = ROOT / "main"
for item in main_dir.iterdir():
    destination = OUTPUT / item.name
    if item.is_dir():
        shutil.copytree(item, destination, dirs_exist_ok=True)
    else:
        shutil.copy2(item, destination)

replacements = 0
for script in OUTPUT.rglob("script.js"):
    source = script.read_text(encoding="utf-8")
    updated = source.replace("const API_BASE = '/api';", f"const API_BASE = '{API_BASE}';")
    if updated != source:
        replacements += 1
        script.write_text(updated, encoding="utf-8")

if replacements == 0:
    raise SystemExit("No storefront API_BASE declarations were found to configure.")
