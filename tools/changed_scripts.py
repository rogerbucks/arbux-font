"""Which overseas scripts must be checked for a change? Prints a JSON list for .github/workflows/checks.yml.

    python3 tools/changed_scripts.py <commit>      # everything that changed since it branched off from that commit
    python3 tools/changed_scripts.py --all
    python3 tools/changed_scripts.py --built <commit>      # every script whose font may differ since that commit, for .github/workflows/previews.yml: no sample

A script counts as changed when its drawing, its description, its known misses, its preview font or a file its drawing uses has changed.
Files that many scripts share would ask for all of them. Then a sample is checked, one for each way of building, and the weekly run checks all.
"""
import ast, functools, glob, json, os, re, subprocess, sys

TOOLS = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(TOOLS)
SAMPLE = ("hebrew", "thai", "hindi", "bopomofo", "cherokee", "nko", "yezidi", "tibetan")      # points, stacked signs, headline, square, small alphabet, joined, known misses, invisible characters
ENGINE = {"glyphs", "skeleton", "build_script", "build_var", "varstroke", "spacing", "slim", "qa_script", "qa_describe", "qa_zoom", "qa_signs", "sign_charts", "qa_weight", "check_script", "changed_scripts", "get_trusted"}
MANY = 12


@functools.cache
def named(name):
    """The files in tools/ that a module names in its import lines, also inside functions."""
    text = open(f"{TOOLS}/{name}.py", encoding="utf8").read(); found = set()
    for line in re.findall(r"^[ \t]*(?:import|from)[ \t]+(.+)", text, re.M):
        found |= {w.split(".")[0] for w in re.split(r"[ ,;]+", line.split(" import ")[0])}
    return {n for n in found if os.path.exists(f"{TOOLS}/{n}.py")}


def uses(name, engine=False):
    """The files in tools/ that a module uses, itself included, with or without the engine."""
    seen, todo = set(), [name]
    while todo:
        n = todo.pop()
        if n not in seen:
            seen.add(n); todo += [m for m in named(n) if engine or m not in ENGINE]
    return seen


def every():
    return sorted(os.path.basename(p)[7:-3] for p in glob.glob(f"{TOOLS}/script_*.py") if not p.endswith("script_parts.py"))


def files_since(base):
    return subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()


def built(base):
    """Every script whose font may differ since a commit. Rather one too many than one too few."""
    scripts, out = every(), set(); shared = uses("build_script", True); need = {s: uses(f"script_{s}", True) for s in scripts}
    for f in files_since(base):
        stem = os.path.splitext(os.path.basename(f))[0]
        if f == "requirements.txt" or f == ".github/constraints.txt" or f.startswith("tools/") and f.endswith(".py") and stem in shared:
            return scripts
        if f.startswith("tools/") and f.endswith(".py"):
            out |= {s for s in scripts if stem in need[s]}
        elif f.startswith("tools/han/"):
            own = {f"chinese_{stem.split('_')[-1]}"} & set(scripts); out |= own or {s for s in scripts if "han_kit" in need[s]}
        elif f.startswith("tools/signs/"):
            own = {stem.split("_")[0]} & set(scripts); out |= own or {s for s in scripts if "signs" in need[s]}
        elif f.startswith("tools/") and not stem.startswith(("qa_", "gallery")) and stem not in ("unicode", "colour_emoji", "bold_caps"):
            return scripts                                      # data that a drawing may read
    return sorted(out)


def main(base):
    scripts = every()
    if base == "--all":
        return scripts
    changed = files_since(base)
    names = ast.literal_eval(re.search(r"^NAMES = ([{].*?[}])", open(f"{TOOLS}/build_script.py", encoding="utf8").read(), re.M)[1])      # read, not imported: this runs before the font tools are installed
    for s in scripts:
        if own := re.search(r"^SCRIPT = dict[(].*?\bname=\"([^\"]+)\"", open(f"{TOOLS}/script_{s}.py", encoding="utf8").read(), re.M):
            names[s] = own[1]
    out, shared = set(), any(f.startswith((".github/", "requirements")) or f[6:-3] in ENGINE for f in changed)
    need = {s: uses(f"script_{s}") for s in scripts}
    for f in changed:
        stem = os.path.splitext(os.path.basename(f))[0]
        if f.startswith(("docs/scripts/", "docs/known-misses/")):
            out |= {stem} & set(scripts)
        elif f.startswith("tools/han/") and stem.split("_")[-1].isdigit():      # tools/han/layout_<set>.txt and countries_<set>.txt
            out |= {f"chinese_{stem.split('_')[-1]}"} & set(scripts)
        elif f.startswith("tools/signs/"):                  # tools/signs/<script>_<part>.txt
            out |= {s for s in scripts if stem.split("_")[0] == s}
        elif f.startswith("preview/") and f.endswith(".ttf"):
            out |= {s for s in scripts if f"Arbux{names.get(s, s.title())}Preview".replace(" ", "") == stem}
        elif f.startswith("tools/") and f.endswith(".py"):
            hit = {s for s in scripts if stem in need[s]}
            if stem.startswith("script_") or len(hit) <= MANY:
                out |= hit
            elif hit:
                shared = True
    return sorted(out | (set(SAMPLE) & set(scripts) if shared else set()))


if __name__ == "__main__":
    print(json.dumps(built(sys.argv[2]) if sys.argv[1] == "--built" else main(sys.argv[1])))
