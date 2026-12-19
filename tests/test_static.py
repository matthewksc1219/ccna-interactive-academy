#!/usr/bin/env python3
"""靜態檢查：index.html 基本結構與關鍵字，唔需要瀏覽器。"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8", errors="strict")
checks = []
def check(name, ok):
    checks.append((name, bool(ok)))
check("doctype/html", "<html" in html.lower())
check("title", bool(re.search(r"<title>.+?</title>", html, re.I | re.S)))
check("CCNA content", "CCNA" in html)
check("localStorage progress", "localStorage" in html)
check("no ad placeholder", "adsbygoogle" not in html.lower())
check("size sane", 50_000 < len(html.encode()) < 16 * 1024 * 1024)
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(ok for _, ok in checks) else 1)
