#!/usr/bin/env python3
"""Rebuild index.html from src/template.html + src/appdata.json (the syllabus content)."""
from pathlib import Path
root = Path(__file__).parent
data = (root / "src/appdata.json").read_text(encoding="utf-8").replace("<", "\\u003c")
html = (root / "src/template.html").read_text(encoding="utf-8").replace("__DATA__", data)
(root / "index.html").write_text(html, encoding="utf-8")
print("Built index.html")
