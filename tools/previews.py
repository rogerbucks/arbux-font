"""The preview fonts of the overseas scripts live on GitHub's Releases page, not in the repository. Fetch them, or publish a new set.

    python3 tools/previews.py get                    # the newest set, into preview/ (about 225 MB; files you have already are kept)
    python3 tools/previews.py get hebrew thai        # only these scripts
    python3 tools/previews.py get --current          # the same, but stop if a drawing has changed since the set was built

.github/workflows/previews.yml runs the rest, every night and when someone asks for it:

    python3 tools/previews.py plan [--all]           # which scripts to build again, shared out over a number of machines
    python3 tools/previews.py pack <folder>          # the newest set with the new fonts from the folder: build/previews-set/
    python3 tools/previews.py publish                # puts that on the Releases page, if any font differs from the newest set, and deletes the older sets

A set is a release of its own, tagged previews-<date>, with one file for each font and three zips. It says from which commit it was built.
A published set is locked, so a new one never changes an old one. Only the newest is kept: any set can be built again from its commit.
"""
import concurrent.futures, datetime, glob, hashlib, json, os, re, shutil, subprocess, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import changed_scripts

ROOT = changed_scripts.ROOT; PREVIEW, SET = f"{ROOT}/preview", f"{ROOT}/build/previews-set"
REPO = "rogerbucks/arbux-font"; TAG = "previews-"; MACHINES = 16


def fetch(url, tries=4):
    ask = urllib.request.Request(url, headers={"User-Agent": "arbux-font"})
    if url.startswith("https://api.github.com/") and (key := os.environ.get("GH_TOKEN")):
        ask.add_header("Authorization", f"Bearer {key}")
    for n in range(tries):
        try:
            with urllib.request.urlopen(ask, timeout=120) as r:
                return r.read()
        except OSError:
            if n == tries - 1:
                raise
            time.sleep(5 * 2 ** n)


def published():
    """Every published set."""
    sets = []
    for page in range(1, 11):
        found = json.loads(fetch(f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}"))
        sets += [r for r in found if r["tag_name"].startswith(TAG) and not r["draft"]]
        if len(found) < 100:
            break
    return sets


def newest():
    """The newest published set, or None."""
    return max(published(), key=lambda r: r["published_at"], default=None)


def commit(release):
    m = re.search(r"Built from commit ([0-9a-f]{40})", release["body"] or ""); return m and m[1]


def file_name(script):
    import build_script as bs
    return bs.family(script).replace(" ", "") + ".ttf"


def get(scripts=(), folder=PREVIEW):
    """Download the newest set, or some fonts of it, and check every file. Returns the release."""
    release = newest()
    if not release:
        sys.exit("No set of preview fonts is published yet. Run the Previews workflow: https://github.com/" + REPO + "/actions/workflows/previews.yml")
    fonts = {a["name"]: a for a in release["assets"] if a["name"].endswith(".ttf")}
    if scripts:
        names = [file_name(s) for s in scripts]
        if lost := [n for n in names if n not in fonts]:
            sys.exit(f"Not in {release['tag_name']}: {', '.join(lost)}")
        fonts = {n: fonts[n] for n in names}
    os.makedirs(folder, exist_ok=True)

    def one(a):
        path = f"{folder}/{a['name']}"; same = lambda data: "sha256:" + hashlib.sha256(data).hexdigest() == a["digest"]
        if os.path.exists(path) and same(open(path, "rb").read()):
            return 0
        data = fetch(a["browser_download_url"])
        if not same(data):
            sys.exit(f"{a['name']}: the download is damaged")
        with open(path + ".part", "wb") as f:
            f.write(data)
        os.replace(path + ".part", path); return 1
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        new = sum(pool.map(one, fonts.values()))
    if not scripts:                                         # a font that is no longer in the set would be counted and packed
        for p in glob.glob(f"{folder}/*.ttf"):
            if os.path.basename(p) not in fonts:
                os.remove(p)
    print(f"{release['tag_name']}: {len(fonts)} fonts in {os.path.relpath(folder, ROOT)}/, {new} downloaded"); return release


def stale(release):
    """The scripts whose drawing may have changed since a set was built: all of them when that can't be told."""
    base = commit(release) if release else None
    if not base or subprocess.run(["git", "merge-base", "--is-ancestor", base, "HEAD"], cwd=ROOT, capture_output=True).returncode:
        return changed_scripts.every()
    return changed_scripts.built(base)


def plan(everything):
    scripts = changed_scripts.every() if everything else stale(newest())
    print(json.dumps([" ".join(scripts[i::MACHINES]) for i in range(min(MACHINES, len(scripts)))]))


def names(font):
    """The font's names without its version number."""
    return [(r.platformID, r.langID, r.nameID, re.sub(r"[0-9]+[.][0-9]{3}", "", r.toUnicode()) if r.nameID in (3, 5) else r.toUnicode()) for r in font["name"].names]


def differs(new, old):
    """Tables that differ between two builds. The build date and the version do not count: a release raises the version, but leaves the preview fonts alone."""
    from fontTools.ttLib import TTFont
    a, b = TTFont(new), TTFont(old); tags = {t for t in (*a.reader.keys(), *b.reader.keys()) if t != "head"}
    return sorted(t for t in tags if t not in a.reader or t not in b.reader or (names(a) != names(b) if t == "name" else a.reader[t] != b.reader[t]))


def pack(new):
    """build/previews-set/: every font, the three zips, and changed.txt with the fonts that differ from the newest set."""
    import build_previews
    old = f"{ROOT}/build/previews-old"; shutil.rmtree(old, ignore_errors=True); shutil.rmtree(SET, ignore_errors=True); os.makedirs(SET); os.makedirs(old)
    if newest():
        get(); shutil.copytree(PREVIEW, old, dirs_exist_ok=True)
    os.makedirs(PREVIEW, exist_ok=True)
    for p in glob.glob(f"{new}/**/*.ttf", recursive=True):
        shutil.copy(p, f"{PREVIEW}/{os.path.basename(p).split('[')[0].removesuffix('.ttf')}.ttf")
    known = {file_name(s) for s in changed_scripts.every()}
    for p in glob.glob(f"{PREVIEW}/*.ttf"):                 # a script that was taken out
        if os.path.basename(p) not in known:
            os.remove(p)
    build_previews.build(SET, None)
    for n in known:
        shutil.copy(f"{build_previews.STAGED}/{n}", SET)
    changed = sorted(n for n in known if not os.path.exists(f"{old}/{n}") or differs(f"{SET}/{n}", f"{old}/{n}")); gone = sorted(set(os.listdir(old)) - known)
    with open(f"{SET}/changed.txt", "w") as f:
        f.write("\n".join(changed + gone))
    print(f"{len(known)} fonts, {len(changed)} new or changed, {len(gone)} taken out")


def notes(tag, head):
    """The text on the set's page: the three zips, then every font by itself."""
    import build_previews as bp, build_script as bs
    link = lambda name: f"https://github.com/{REPO}/releases/download/{tag}/{name}"; mb = lambda name: (lambda n: f"{n / 1e6:.1f} MB" if n > 1e6 else f"{n / 1e3:.0f} KB")(os.path.getsize(f"{SET}/{name}"))
    scripts = sorted(changed_scripts.every(), key=lambda s: re.sub(r"\d+", lambda n: n[0].zfill(3), bs.family(s)).lower())
    out = ["Arbux fonts for writing systems beyond Latin, Greek and Cyrillic. Free to download, install and use.\n",
           f"⚠️ **{bp.WARNING}** Please don't use them where a wrong letter matters, such as signs, medicine labels or teaching. Looks wrong to you? [Tell us](https://github.com/{REPO}/issues).\n",
           "| Everything in one zip | What is in it | Size |\n|---|---|---|"]
    out += [f"| [{kind.removeprefix('Preview-').replace('-', ' ')}]({link(bp.zip_name(kind, None))}) | {what} | {mb(bp.zip_name(kind, None))} |" for kind, what in bp.SETS]
    out.append("\nEach zip lists the known weak spots of its fonts.")
    for kind, _ in bp.SETS:
        out += [f"\n<details><summary>One font at a time: {kind.removeprefix('Preview-').replace('-', ' ')}</summary>\n", "| Font | For | Size |\n|---|---|---|"]
        out += [f"| [{bs.family(s)[6:-8]}]({link(file_name(s))}) | {bp.about(s)} | {mb(file_name(s))} |" for s in scripts if bp.folder(s) == kind] + ["\n</details>"]
    out += [f"\nThese are the newest previews when they were made. The main fonts are in the [latest release](https://github.com/{REPO}/releases/latest).\n", f"Built from commit {head}"]
    return "\n".join(out) + "\n"


def gh(*args, tries=1):
    for n in range(tries):
        r = subprocess.run(["gh", *args], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        print(r.stderr.strip(), file=sys.stderr); time.sleep(60 * (n + 1) if n < tries - 1 else 0)
    sys.exit(f"gh {' '.join(args[:3])} failed")


def clean(tag):
    """Delete the sets older than the one just published. Main releases and drafts are never touched, and nothing is deleted unless that set is the newest."""
    sets = [r for r in published() if r["prerelease"] and re.fullmatch(TAG + r"\d{4}-\d\d-\d\d([.]\d+)?", r["tag_name"])]
    last = max(sets, key=lambda r: r["published_at"], default=None)
    if not last or last["tag_name"] != tag:
        sys.exit(f"{tag} is published, but GitHub does not list it as the newest set, so no older set was deleted")
    for r in sets:
        if r["published_at"] < last["published_at"]:        # its tag stays, so the commit it was built from can still be found
            gh("api", "-X", "DELETE", f"repos/{REPO}/releases/{r['id']}", tries=3); print(f"Deleted the older set {r['tag_name']}")


def publish():
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip(); last = newest(); text = f"{ROOT}/build/previews-notes.md"
    if last and not open(f"{SET}/changed.txt").read():      # the same fonts: note that they are up to date, so that nobody builds them again tomorrow
        with open(text, "w", encoding="utf8") as f:
            f.write(re.sub(r"Built from commit [0-9a-f]{40}", f"Built from commit {head}", last["body"]))
        gh("release", "edit", last["tag_name"], "--repo", REPO, "--notes-file", text); print(f"No font changed: {last['tag_name']} stays the newest"); return
    day = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    used = {r["ref"].removeprefix("refs/tags/") for r in json.loads(gh("api", f"repos/{REPO}/git/matching-refs/tags/{TAG}{day}"))}      # a locked release keeps its tag even after it is deleted
    tag = next(t for t in (f"{TAG}{day}", *(f"{TAG}{day}.{n}" for n in range(2, 99))) if t not in used)
    for r in json.loads(gh("api", f"repos/{REPO}/releases?per_page=100")):
        if r["draft"] and r["tag_name"].startswith(TAG):    # what a run that stopped halfway left behind
            gh("api", "-X", "DELETE", f"repos/{REPO}/releases/{r['id']}")
    with open(text, "w", encoding="utf8") as f:
        f.write(notes(tag, head))
    gh("release", "create", tag, "--repo", REPO, "--draft", "--prerelease", "--latest=false", "--target", head, "--title", f"Preview fonts, {int(day[8:])} {datetime.date.fromisoformat(day):%B %Y}", "--notes-file", text)
    files = sorted(p for p in glob.glob(f"{SET}/*") if p.endswith((".ttf", ".zip")))
    for i in range(0, len(files), 20):                      # GitHub slows down whoever sends too much at once
        gh("release", "upload", tag, "--repo", REPO, "--clobber", *files[i:i + 20], tries=5)
    there = {a["name"]: a["size"] for a in json.loads(gh("release", "view", tag, "--repo", REPO, "--json", "assets"))["assets"]}
    if there != {os.path.basename(p): os.path.getsize(p) for p in files}:
        sys.exit(f"{tag} is not complete, so it stays a draft")
    gh("release", "edit", tag, "--repo", REPO, "--draft=false", "--prerelease", "--latest=false"); print(f"Published: https://github.com/{REPO}/releases/tag/{tag}")
    clean(tag)


def main(args):
    if args[:1] == ["get"]:
        release = get([a for a in args[1:] if not a.startswith("-")])
        if "--current" in args and (old := stale(release)):
            sys.exit(f"{release['tag_name']} is older than the drawings of {len(old)} scripts ({', '.join(old[:8])}{' ...' if len(old) > 8 else ''}). Run the Previews workflow first: "
                     f"https://github.com/{REPO}/actions/workflows/previews.yml")
    elif args[:1] == ["plan"]:
        plan("--all" in args)
    elif args[:1] == ["pack"] and len(args) == 2:
        pack(args[1])
    elif args == ["publish"]:
        publish()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
