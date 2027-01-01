"""The public website (GitHub Pages): the fonts at a fixed address, the character review page and the two reading tests.

    python3 tools/previews.py get           # the preview fonts of the overseas scripts
    python3 tools/make_review_page.py       # build/review/
    python3 tools/make_site.py              # build/site/, a few seconds

Every page uses the one set of web fonts in fonts/, so no page has a font inside it and a new release reaches them all. web/arbux.css names
the fonts for any other page. Roger, 2027-01-01: nothing is collected. There is no database, flags and answers stay in the visitor's own browser, and the only way out is a
GitHub issue that the visitor submits. No page asks for or holds personal details. .github/workflows/pages.yml publishes it.
"""
import glob, hashlib, os, re, shutil, subprocess, sys, tempfile, urllib.parse
from fontTools.ttLib import TTFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = f"{ROOT}/build/site"; TESTS = f"{ROOT}/workshop/reader-test"
LIMIT = 1_000_000_000                       # GitHub's limit for a site
read = lambda p: open(p, encoding="utf8").read()
digest = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
variable = lambda name, axes="opsz,wght": "fonts/variable/" + urllib.parse.quote(f"{name}[{axes}].woff2")


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w", encoding="utf8").write(text)


def swap(text, old, new):
    """Replace something that must be there exactly once, so that a change to a page can't pass by unseen."""
    if text.count(old) != 1: sys.exit(f"Found {text.count(old)} times, expected once: {old}")
    return text.replace(old, new)


def review():
    """The review page, with its copies of the web fonts replaced by the site's own."""
    if not os.path.exists(f"{ROOT}/build/review/packs"): sys.exit("No review page in build/review/: run tools/make_review_page.py first")
    shutil.copytree(f"{ROOT}/build/review", f"{OUT}/review", ignore=shutil.ignore_patterns("before"))
    ours = {digest(p): os.path.relpath(p, OUT) for p in glob.glob(f"{OUT}/fonts/**/*.woff2", recursive=True)}; css = read(f"{OUT}/review/fonts.css")
    for p in glob.glob(f"{OUT}/review/fonts/*.woff2"):
        same = ours.get(digest(p)); name = os.path.basename(p)
        if not same: sys.exit(f"{name} on the review page is not one of the fonts in fonts/: make the page again")
        css = css.replace(f"url(fonts/{name})", f"url(../{urllib.parse.quote(same)})"); os.remove(p)
    if "url(fonts/" in css: sys.exit("The review page names a font that it doesn't have")
    os.rmdir(f"{OUT}/review/fonts"); write(f"{OUT}/review/fonts.css", css)
    page = re.sub(r'<meta name="claude:search"[^>]*>\n', "", read(f"{HERE}/review_page.html"))
    write(f"{OUT}/review/index.html", swap(page, '<html lang="en">', '<html lang="en" data-public>'))


def reading_test(source, to, fonts, title, version):
    """A reading test that loads its fonts. It starts only when all of them are there: a stand-in font would spoil the answers."""
    page = re.sub(r'<meta name="claude:search"[^>]*>\n', "", read(source)); up = "../" * (to.count("/") + 1)
    for mark, (face, path) in fonts.items():
        page = swap(page, f"font-family:{face};font-weight:200 800;src:url(data:font/woff2;base64,%{mark}%)", f"font-family:{face};font-weight:200 800;font-display:block;src:url({up}{path}) format('woff2')")
    page = swap(page, title, f"{title[:-1]}+', fonts {version}',")             # answers from different fonts must not be mixed up
    faces = [f for f, _ in fonts.values()]
    page = swap(page, "else start();\n", f"""else Promise.all({faces}.map(f=>document.fonts.load('20px '+f))).then(r=>{{if(!r.every(x=>x.length))throw 0;start()}})
 .catch(()=>{{$('view').innerHTML='<h1>The letters did not load</h1><p>Check the connection, then open this page again.</p>'}});\n""")
    write(f"{OUT}/{to}/index.html", page)


def check():
    """Roger, 2027-01-01: no database and no personal details. A page may only fetch the site's own files and may only name GitHub."""
    for p in glob.glob(f"{OUT}/**/*.html", recursive=True):
        text = read(p); name = os.path.relpath(p, OUT)
        for what, bad in (("another site", r"https?://(?!github\.com/rogerbucks/arbux-font)[^\s'\"<]+"), ("a way to send data", r"sendBeacon|XMLHttpRequest|WebSocket|<form|method:\s*'POST"), ("an email address", r"[\w.]+@[\w-]+\.[a-z]{2,}"),
                          ("a question about the person", r"(?i)how old|your name(?! *,)(?<!GitHub name)|your age|is reading often")):
            if found := re.search(bad, text): sys.exit(f"{name} holds {what}: {found[0]}")


def main():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    for d in ("variable", "static", "colour"): shutil.copytree(f"{ROOT}/fonts/{d}", f"{OUT}/fonts/{d}")
    shutil.copytree(f"{ROOT}/web", f"{OUT}/web"); shutil.copy(f"{ROOT}/OFL.txt", OUT)
    version = f"{TTFont(f'{ROOT}/fonts/variable/ArbuxSans[opsz,wght].woff2', lazy=True)['head'].fontRevision:.3f}"
    review()
    sans, easy = variable("ArbuxSans"), variable("ArbuxEasyRead")
    reading_test(f"{TESTS}/page.html", "reader-test", {"Sans": ("F0", sans), "Easy": ("F1", easy), "Joined": ("F2", variable("ArbuxJoined", "wght"))}, "'Arbux reader test, version 2',", version)
    with tempfile.TemporaryDirectory() as tmp:          # Easy Read with a plain a exists only for this test, so it is made from today's fonts
        subprocess.run([sys.executable, f"{TESTS}/settings/make_fonts.py", ROOT, tmp], check=True, stdout=subprocess.DEVNULL)
        os.makedirs(f"{OUT}/reader-test/settings"); shutil.copy(f"{tmp}/EasyPlain.woff2", f"{OUT}/reader-test/settings/")
    reading_test(f"{TESTS}/settings/page.html", "reader-test/settings", {"Sans": ("Sans", sans), "EasyTail": ("Tail", easy), "EasyPlain": ("Plain", "reader-test/settings/EasyPlain.woff2")}, "'Arbux settings test, version '+VERSION,", version)
    write(f"{OUT}/index.html", swap(read(f"{HERE}/site_page.html"), "%VERSION%", version))
    check()
    files = [p for p in glob.glob(f"{OUT}/**/*", recursive=True) if os.path.isfile(p)]; size = sum(map(os.path.getsize, files))
    if size > LIMIT: sys.exit(f"{size / 1e6:.0f} MB is over GitHub's limit for a site, {LIMIT / 1e6:.0f} MB")
    print(f"Arbux {version}: {len(files)} files, {size / 1e6:.0f} MB in build/site/")


if __name__ == "__main__":
    main()
