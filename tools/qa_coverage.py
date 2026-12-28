"""Which characters of Unicode are in no Arbux font? Runs in every build and on every pull request.

    python3 tools/qa_coverage.py             # report on fonts/ and docs/preview-characters.txt: build/qa/coverage.md
    python3 tools/qa_coverage.py --list      # the same, with the code of every missing character
    python3 tools/qa_coverage.py --newer     # is there a newer Unicode than the list in tools/unicode.txt?
    python3 tools/qa_coverage.py --update    # fetch the newest list from unicode.org

Counted together: Arbux Sans, Mono and Colour, and the preview fonts of the overseas scripts. Those fonts are downloads (tools/previews.py), so
docs/preview-characters.txt says what is in each. tools/check_script.py writes it, and compares it with the font at every check. A character that should show and is in none of them
must be in docs/coverage-gaps.txt, with a reason. Anything else that is missing is new: the check fails and names it.
"""
import glob, os, re, sys, unicodedata, urllib.request
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST, GAPS, OUT = f"{ROOT}/tools/unicode.txt", f"{ROOT}/docs/coverage-gaps.txt", f"{ROOT}/build/qa/coverage.md"
PREVIEWS = f"{ROOT}/docs/preview-characters.txt"
SITE = "https://www.unicode.org/Public/UCD/latest"
UNSEEN = {"Cc", "Cf", "Cs", "Co", "Zs", "Zl", "Zp"}          # controls, spaces and codes kept for private use: nothing to draw
SHOWN = {0x600, 0x601, 0x602, 0x603, 0x604, 0x605, 0x6DD, 0x70F, 0x890, 0x891, 0x8E2, 0x110BD, 0x110CD}      # called controls, but drawn


def spans(codes):
    """{1, 2, 3, 7} as [(1, 3), (7, 7)]."""
    out = []
    for u in sorted(codes):
        if out and out[-1][1] == u - 1:
            out[-1][1] = u
        else:
            out.append([u, u])
    return [tuple(x) for x in out]


def text(codes, sep=" "):
    return sep.join(f"{a:04X}" + (f"-{b:04X}" if b > a else "") for a, b in spans(codes))


def codes(words):
    out = set()
    for w in words.split():
        a, _, b = w.partition("-"); out |= set(range(int(a, 16), int(b or a, 16) + 1))
    return out


def fetch(name):
    with urllib.request.urlopen(f"{SITE}/{name}", timeout=60) as r:
        return r.read().decode()


def newest():
    return re.search(r"[Vv]ersion (\d+\.\d+\.\d+)", fetch("ReadMe.txt"))[1]


def update():
    """Write tools/unicode.txt: each block with the characters in it that should show."""
    show, first = set(), 0
    for line in fetch("ucd/UnicodeData.txt").splitlines():
        u, name, kind = line.split(";")[:3]; u = int(u, 16)
        if name.endswith("First>"):
            first = u
        elif (kind not in UNSEEN or u in SHOWN) and "VARIATION SELECTOR" not in name:
            show |= set(range(first, u + 1)) if name.endswith("Last>") else {u}
    rows = []
    for a, b, name in re.findall(r"^([0-9A-F]+)\.\.([0-9A-F]+); (.+)$", fetch("ucd/Blocks.txt"), re.M):
        if here := show & set(range(int(a, 16), int(b, 16) + 1)):
            rows.append(f"{name}: {text(here)}\n")
    version = newest()
    with open(LIST, "w") as f:
        f.write(f"# Unicode {version}: the characters that should show, block by block. Written by tools/qa_coverage.py --update\n" + "".join(rows))
    print(open(LIST).readline().strip())


def unicode_list():
    head, *rows = open(LIST).read().splitlines()
    return re.search(r"Unicode ([\d.]+)", head)[1], {n: codes(c) for n, c in (r.rsplit(": ", 1) for r in rows)}


def gaps():
    """[(characters, status, reason)] from docs/coverage-gaps.txt."""
    out = []
    for line in open(GAPS):
        if line.strip() and not line.startswith("#"):
            c, status, why = (x.strip() for x in line.split("|", 2))
            if status not in ("to draw", "left out") or not why:
                sys.exit(f"{GAPS}: this line needs 'to draw' or 'left out', and a reason: {line.strip()}")
            out.append((codes(c), status, why))
    return out


def previews():
    """{script: the characters in its preview font} from docs/preview-characters.txt."""
    with open(PREVIEWS, encoding="utf8") as f:
        return {s: codes(c) for s, c in (line.rstrip("\n").split(": ", 1) for line in f if line[0] != "#")}


def save_preview(script, characters):
    rows = {**previews(), script: characters}
    with open(PREVIEWS, "w", encoding="utf8") as f:
        f.write("# The characters in the preview font of each script. Written by: python3 tools/check_script.py <script> --save\n" + "".join(f"{s}: {text(c)}\n" for s, c in sorted(rows.items())))


def fonts():
    """{name of a group of fonts: the characters in it}."""
    have = lambda pattern: set().union(*(TTFont(f, lazy=True).getBestCmap() for f in glob.glob(f"{ROOT}/{pattern}")))
    return {"Arbux Sans": have("fonts/variable/ArbuxSans*.woff2"), "Arbux Mono": have("fonts/variable/ArbuxMono*.woff2"),
            "Arbux Colour": have("fonts/colour/*.woff2"), "Preview fonts": set().union(*previews().values())}


def main(args=()):
    if "--update" in args:
        update(); return 0
    version, blocks = unicode_list()
    if "--newer" in args:
        new = newest(); print(f"unicode.org has {new}, the list here is {version}")
        if new != version:
            print("::warning title=New Unicode version::Run: python3 tools/qa_coverage.py --update, then draw the new characters or list them in docs/coverage-gaps.txt")
        return 0
    have = fonts(); drawn = set().union(*have.values()); every = set().union(*blocks.values()); missing = every - drawn; known = gaps()
    listed = set().union(set(), *(c for c, _, _ in known)); fresh = missing - listed; done = listed & drawn
    where = lambda c: ", ".join(n for n, b in blocks.items() if b & c)
    name = lambda u: f"U+{u:04X} {unicodedata.name(chr(u), '')}".strip()
    L = [f"# Characters in no Arbux font\n\n**{len(every & drawn):,} of {len(every):,}** characters of Unicode {version} are drawn ({len(every & drawn) / len(every):.1%}). "
         f"{len(missing):,} are missing: {len(missing & listed):,} are on the list of known gaps and {len(fresh):,} are new.\n",
         "| Fonts | Characters | Only here |\n|---|---|---|"]
    for n, c in have.items():
        L.append(f"| {n} | {len(c & every):,} | {len(c & every - set().union(*(v for k, v in have.items() if k != n))):,} |")
    if fresh:
        L += ["\n## New: not drawn, and not on the list\n", *(f"- {n}: " + ", ".join(name(u) for u in sorted(b & fresh)[:12]) + (f" and {len(b & fresh) - 12:,} more" if len(b & fresh) > 12 else "") for n, b in blocks.items() if b & fresh),
              "\nDraw them, or add them to docs/coverage-gaps.txt with a reason."]
    for status, title in (("to draw", "Still to draw"), ("left out", "Left out on purpose")):
        rows = [(c & missing, why) for c, s, why in known if s == status and c & missing]
        if rows:
            L += [f"\n## {title}\n", "| Missing | Where | Why |\n|---|---|---|", *(f"| {len(c):,} | {where(c)} | {why} |" for c, why in rows)]
    if done:
        L.append(f"\nNow drawn, so take them off docs/coverage-gaps.txt: {text(done)}")
    if "--list" in args:
        L += ["\n## Every missing character\n", *(f"- {n}: {text(b & missing)}" for n, b in blocks.items() if b & missing)]
    os.makedirs(os.path.dirname(OUT), exist_ok=True); report = "\n".join(L) + "\n"; open(OUT, "w").write(report); print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a").write(report)
    if fresh:
        print(f"::error title=Missing characters::{len(fresh)} characters are in no Arbux font and not in docs/coverage-gaps.txt: {where(fresh)}")
    return 1 if fresh else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
