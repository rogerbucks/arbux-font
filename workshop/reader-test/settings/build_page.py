"""Puts the fonts into the settings page. Usage: build_page.py <folder with page.html and fonts> <out.html>"""
import base64, sys
d = sys.argv[1]
t = open(f"{d}/page.html").read()
for n in ("Sans", "EasyTail", "EasyPlain"):
    t = t.replace(f"%{n}%", base64.b64encode(open(f"{d}/{n}.woff2", "rb").read()).decode())
open(sys.argv[2], "w").write(t)
