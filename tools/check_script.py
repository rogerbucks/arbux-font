"""Build one overseas script and run every check on it, as GitHub does before it goes in (docs/overseas-scripts.md, "Checked by GitHub").

    python3 tools/check_script.py yezidi             # build, check, compare with docs/known-misses/yezidi.txt and with the font in preview/
    python3 tools/check_script.py yezidi --save      # the same, then put the new font in preview/
    python3 tools/check_script.py yezidi --list      # the same, and add new misses to docs/known-misses/yezidi.txt: write the reason in the last column

A miss blocks unless it is listed. A listed miss blocks when it gets worse than the number in its line.
"""
import concurrent.futures, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_script as bs
import qa_script as qa
import qa_weight as qw
from fontTools.ttLib import TTFont

ROOT = bs.bv.ROOT; PREVIEW = f"{ROOT}/preview"; KNOWN = f"{ROOT}/docs/known-misses"
WHAT = {"complete": "characters missing", "reading": "letters misread per 1,000 (worst of three sizes)", "shape": "letters that stand out", "text": "faults in words and pairs",
        "description": "forms that differ from the description", "zoom": "drawings with a fault when zoomed in", "signs": "signs with a fault", "countries": "country forms or vertical measures that are wrong"}


def commands(script):
    if hasattr(__import__(f"script_{script}"), "QA") and "codes" in __import__(f"script_{script}").QA:
        return {"signs": ["qa_signs.py", script]}            # hieroglyphs and other signs have checks of their own
    c = {k: ["qa_script.py", script, "--only", str(i)] for i, k in enumerate(("complete", "reading", "shape", "text"), 1)}
    if os.path.exists(f"{ROOT}/docs/scripts/{script}.txt"):
        c["description"] = ["qa_describe.py", script]
    if getattr(__import__(f"script_{script}"), "VERTICAL", False):
        c["countries"] = ["qa_countries.py", script]
    return {**c, "zoom": ["qa_zoom.py", script]}


def misses(check, code, out):
    """How many misses a check found: 0 when it passes, None when it did not run to its end."""
    n = lambda p: [int(x) for x in re.findall(p, out)]
    if check == "signs":
        if "4 bold:" not in out:
            return None
        left = lambda k: next((int(b) - int(a) for a, b, end in re.findall(rf"^{k}: ([0-9]+) of ([0-9]+)(.*)", out, re.M) if "PASS" not in end), 0)      # what the check itself passes does not count
        room = re.search(r"^3 room: (?!PASS)(.*)", out, re.M)
        return left("1 complete") + left("2 matching") + left("6 text") + (max(1, len(re.findall(r"[0-9A-F]{4,5}:[0-9]+", room[1]))) if room else 0)
    if check in ("complete", "reading", "shape", "text", "countries") and "RESULT:" not in out or check == "zoom" and "with a fault" not in out or check == "description" and "RESULT:" not in out:
        return None
    if code == 0:
        return 0
    if check == "complete":
        a, b = re.search(r"1 complete: (\d+) of (\d+)", out).groups(); return int(b) - int(a)
    if check == "reading":
        return max(float(x) for x in re.search(r"^  Arbux 400\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", out, re.M).groups())
    if check == "shape":
        return n(r"(?:standing out: |\n  )Arbux (\d+)(?:,| of \d+,) each trusted")[0]
    if check == "countries":
        return n(r"RESULT: (\d+) wrong")[0]
    if check == "text":
        return sum(int(x) for x in re.findall(r"': (\d+)", re.search(r"^4 real text.*", out, re.M)[0])) or 1
    return sum(n(r"(?:description|stroke by stroke): (\d+) differ")) if check == "description" else n(r"(\d+) with a fault")[0]


def facts(check, out):
    """What a check complained about, in one line for the list of known misses."""
    some = lambda cs: " ".join(list(dict.fromkeys(cs))[:12]) + (" and more" if len(set(cs)) > 12 else ""); say = []
    if check == "description":
        if "stroke by stroke" in out:
            r = re.search(r"differ\n  (.*)\n  (published fonts|two national forms).* against each other: (.*)", out); say.append(f"strokes missing or out of place: {some(re.findall(r'([^ 0-9])[0-9]+', r[1]))} ({r[2]}: {r[3]})")
        for w, name in (("200", "Light"), ("400", "Regular"), ("800", "ExtraBold")):
            for i, part in enumerate(re.findall(rf"^{w} .*?: (\d+) differ\n((?:  U[+].*\n)*)", out, re.M)):
                say.append(f"{name}{' tiny text' if i else ''} {part[0]}: {some([chr(int(u, 16)) for u in re.findall(r'^  U[+]([0-9A-F]+)', part[1], re.M)])}")
    elif check == "shape":
        r = re.search(r"each trusted font against the rest (.*)", out); say.append(f"{some(re.findall(r'^  (\S+) [A-Z].*: ', out, re.M) or re.findall(r'(\S>\S)', out))} (published fonts: {r[1] if r else '?'})")
    elif check == "text":
        for kind, ex in re.findall(r"^  ([a-z][^:\n]+): (.*)", out.split("4 real text")[-1], re.M):
            say.append(f"{kind}: {some(re.findall(r'(\S+) [(]', ex)[:6])}")
    elif check == "reading":
        r = re.search(r"^  Arbux 400\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*(.*)", out, re.M); m = re.search(r"FAIL (\[.*\])", out.replace("np.float64(", "").replace(")", ""))
        say.append(f"at 12, 16, 40px {r[1]}, {r[2]}, {r[3]} (published fonts {m[1] if m else '?'}); most often {r[4]}")
    elif check == "zoom":
        say.append(some(re.findall(r"^\S+ (\S)  ", out, re.M)))
    elif check == "signs":
        say += [x[:220] for x in re.findall(r"^(?:1 complete|2 matching|3 room): (.*)", out, re.M) if "PASS" not in x]
    return "; ".join(say)


def limit(script, check, most):
    """The recogniser and the drawing of small letters differ a little between computers, so reading may be a tenth and one letter worse than listed."""
    return most * 1.1 + 1000 / len(qa.config(script)["letters"]) if check == "reading" and most else most


def known(script):
    """{check: (most misses allowed, reason)} from docs/known-misses/<script>.txt."""
    path = f"{KNOWN}/{script}.txt"; rows = {}
    for line in open(path, encoding="utf8") if os.path.exists(path) else ():
        if line.strip() and not line.startswith("#"):
            check, most, why = (x.strip() for x in line.split("|", 2))
            if check not in WHAT or not why or "TODO" in why:
                sys.exit(f"{path}: this line needs a check name, a number and a reason: {line.strip()}")
            rows[check] = (float("inf") if most == "not run" else float(most), why)
    return rows


def names(font):
    """The font's names without its version number."""
    return [(r.platformID, r.langID, r.nameID, re.sub(r"[0-9]+[.][0-9]{3}", "", r.toUnicode()) if r.nameID in (3, 5) else r.toUnicode()) for r in font["name"].names]


def differs(new, old):
    """Tables that differ between two builds. The build date and the version do not count: a release raises the version, but leaves the preview fonts alone."""
    a, b = TTFont(new), TTFont(old); tags = {t for t in (*a.reader.keys(), *b.reader.keys()) if t != "head"}
    return sorted(t for t in tags if t not in a.reader or t not in b.reader or (names(a) != names(b) if t == "name" else a.reader[t] != b.reader[t]))


def preview_path(script):
    return f"{PREVIEW}/{os.path.basename(bs.font_path(script)).split('[')[0]}.ttf"


def main():
    script = sys.argv[1]; tools = os.path.dirname(os.path.abspath(__file__)); run = lambda a: subprocess.run([sys.executable, f"{tools}/{a[0]}", *a[1:]], capture_output=True, text=True, cwd=ROOT)
    allowed = known(script); r = run(["build_script.py", script]); print(r.stdout[-400:])
    if r.returncode:
        print(r.stderr[-3000:]); print(f"::error title={script}::The font does not build"); return 1
    jobs = commands(script); rows, new, logs, full = [], {}, {}, {}
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        done = dict(zip(jobs, pool.map(run, jobs.values())))
    for check, r in done.items():
        n = misses(check, r.returncode, r.stdout); full[check] = r.stdout; logs[check] = r.stdout[-6000:] + (r.stderr[-2000:] if n is None else ""); most, why = allowed.get(check, (0, ""))
        print(f"::group::{script}: {check}"); print(logs[check]); print("::endgroup::")
        found = "did not run" if n is None else f"{n:g} {WHAT[check]}"
        if n == 0:
            rows.append((check, "✅ Pass", "" if not why else "No longer missed: remove its line from docs/known-misses/"))
        elif (float("inf") if n is None else n) <= limit(script, check, most):
            rows.append((check, "🟡 Known miss", f"{found}. {why}")); print(f"::warning title={script}, {check}, known miss::{found}. Listed in docs/known-misses/{script}.txt")      # no letters here: GitHub's runner cuts a long line in the middle of a rare one and stops
        else:
            new[check] = n; rows.append((check, "❌ New miss", found + (f", more than the {most:g} listed" if why else ""))); print(f"::error title={script}, {check}::{found}, not listed in docs/known-misses/{script}.txt")
    font = bs.font_path(script); saved = preview_path(script)
    if "--save" in sys.argv:
        os.makedirs(PREVIEW, exist_ok=True)
        if not os.path.exists(saved) or differs(font, saved):          # an unchanged font is left alone: every new copy stays in the repository's history
            shutil.copy(font, saved)
    off = ["no file"] if not os.path.exists(saved) else differs(font, saved)
    rows.append(("font in preview/", "✅ Matches the drawings" if not off else "❌ Out of date", "" if not off else f"{', '.join(off)}. Run: python3 tools/check_script.py {script} --save"))
    if off:
        print(f"::error title={script}, preview font::{os.path.basename(saved)}: {', '.join(off)}")
    if "--list" in sys.argv and new:
        os.makedirs(KNOWN, exist_ok=True); path = f"{KNOWN}/{script}.txt"; keep = [f"{c} | {m:g} | {w}" for c, (m, w) in allowed.items() if c not in new]
        with open(path, "w", encoding="utf8") as f:
            f.write(f"# {bs.NAMES.get(script, script.title())}: checks not passed yet. check | most misses allowed | reason\n" + "\n".join(keep + [f"{c} | {'not run' if n is None else f'{n:g}'} | TODO why. {facts(c, full[c])}" for c, n in new.items()]) + "\n")
    if w := qw.judge(qw.font(font), qw.english()):          # stroke width: a report, it never blocks (tools/qa_weight.py)
        dark, _, pale, heavy = w; say = f"{dark:.2f} times as dark as English, {qw.verdict(dark)}; {len(pale)} pale and {len(heavy)} heavy characters"
        rows.append(("stroke width", "✅ Even" if qw.verdict(dark) == "even" else "🟡 Look", say))
        if qw.verdict(dark) != "even":
            print(f"::warning title={script}, stroke width::{say}")
    table = f"### {bs.NAMES.get(script, script.title())}\n| Check | Result | |\n|---|---|---|\n" + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in rows)
    print(table)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8").write(table)
    return 1 if new or off else 0


if __name__ == "__main__":
    sys.exit(main())
