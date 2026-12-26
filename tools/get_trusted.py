"""Fetch what the checks of one or more overseas scripts need: published fonts to measure against, a text recogniser and word lists.

    python3 tools/get_trusted.py hebrew tamil      # system packages (apt-get, needs root or sudo) and fonts into build/trusted/

GitHub runs this before tools/check_script.py. Published fonts are only measured, never copied, and never committed.
A font that is neither a system package nor on npm as @fontsource/<name> needs a line in SOURCES.
"""
import concurrent.futures, glob, io, os, subprocess, sys, tarfile, tempfile, time, urllib.request, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
import qa_script as qa

RAW = "https://raw.githubusercontent.com/"
R12A = RAW + "r12a/shared/cd5cf183dd05d05425b3cf4c16b5283e1d919b76/webfonts/"
CJK = RAW + "notofonts/noto-cjk/f8d157532fbfaeda587e826d4cd5b21a49186f7c/Sans/OTF/"
LENT = RAW + "Bry10022/Lentariso/69de4103d0548f25714c43615abce9fc8790868f/TTFs/Lentariso-Re.ttf"
REL = "https://github.com/notofonts/{0}/releases/download/{1}-v1.000/{1}-v1.000.zip!{1}/hinted/ttf/{1}-Regular.ttf"      # a file inside a zip
NOW = RAW + "notofonts/notofonts.github.io/fd17544827d0f0b9bb0c4c062f157bc2b324eea2/fonts/{0}/hinted/ttf/{0}-Regular.ttf"      # Noto fonts as they are now: the system package is from 2020
SOURCES = {                 # name after "npm/" in a script's settings: address, fixed to one version
    "lentariso": LENT,
    "mallige-unicode": RAW + "TantryTuluFonts/mallige_unicode/be241ec0735e019d500b7d812664218a4ec0879b/Mallige_Unicode_v2.ttf",
    "noto-sans-signwriting": NOW.format("NotoSansSignWriting"),
    "noto-sans-duployan": NOW.format("NotoSansDuployan"),       # the package shows arrows beside the letters, and its letters do not join
    "noto-sans-gurung-khema": REL.format("gurung-khema", "NotoSansGurungKhema"),
    "noto-serif-hentaigana": RAW + "notofonts/notofonts.github.io/fd17544827d0f0b9bb0c4c062f157bc2b324eea2/fonts/NotoSerifHentaigana/hinted/ttf/NotoSerifHentaigana-Regular.ttf",
    "noto-serif-ol-onal": REL.format("ol-onal", "NotoSerifOlOnal"),
    "noto-sans-cjk-jp": CJK + "Japanese/NotoSansCJKjp-Regular.otf",
    "noto-sans-cjk-sc": CJK + "SimplifiedChinese/NotoSansCJKsc-Regular.otf",
    "noto-sans-cjk-tc": CJK + "TraditionalChinese/NotoSansCJKtc-Regular.otf",
    "noto-serif-tai-yo": R12A + "notoseriftaiyo-regular-webfont.woff2",
    "tolong-siki": R12A + "uni11db0tolongsiki-webfont.woff2",
    "wolof-garay": R12A + "wolofgaraysansserif-webfont.woff2",
}
JURC = RAW + "harjitmoe/jurchen-fonts/19c4c73a481555078a20b2ae6a255c35f39f0283/dist/Jurchen.ttc#"               # a collection: # and the font's number
FILES = {                   # file name of a font named by its path in a script's settings, in no system package
    "NewGardiner.ttf": RAW + "nederhof/newgardiner/ada0a764a520923ed05bc4a3198b043a0010661c/fonts/NewGardiner.ttf",
    "JurchenBerlin.ttf": JURC + "0", "JurchenBeijing.ttf": JURC + "1", "JurchenTianyige.ttf": JURC + "2", "JurchenToyoBunko.ttf": JURC + "3",
}
PACKAGED = {"wqy-microhei": ("fonts-wqy-microhei", "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc")}      # a collection: its first font
NOTO = RAW + "notofonts/notofonts.github.io/main/fonts/{0}/hinted/ttf/{0}-Regular.ttf"                     # Noto fonts newer than the system package
APT = {"dejavu": "fonts-dejavu", "freefont": "fonts-freefont-ttf", "noto": "fonts-noto-core", "nanum": "fonts-nanum", "tlwg": "fonts-thai-tlwg-ttf",
       "samyak-fonts": "fonts-samyak-taml fonts-samyak-gujr fonts-samyak-orya", "Gubbi": "fonts-gubbi", "Navilu": "fonts-navilu", "malayalam": "fonts-smc-rachana",
       "sinhala": "fonts-lklug-sinhala", "aboriginal": "fonts-lg-aboriginal", "ancient-scripts": "fonts-ancient-scripts", "tagmukay": "fonts-sil-tagmukay", "droid": "fonts-droid-fallback",
       "culmus": "culmus", "tibetan-machine": "fonts-tibetan-machine", "padauk": "fonts-sil-padauk",
       **{f"lohit-{a}": f"fonts-lohit-{b}" for a, b in dict(bengali="beng-bengali", devanagari="deva", gujarati="gujr", kannada="knda", malayalam="mlym", oriya="orya", punjabi="guru", tamil="taml", telugu="telu").items()}}
SKIP = ("latin", "latin-ext", "cyrillic", "cyrillic-ext", "greek", "greek-ext", "vietnamese", "math", "symbols")


def download(url):
    """The file, trying again after a pause: a busy server should not fail a check."""
    for wait in (5, 15, 30, None):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except OSError as e:
            if wait is None or getattr(e, "code", 503) in (403, 404):
                raise
            time.sleep(wait)


def package(path):
    """The system package that holds a font file."""
    d = os.path.normpath(path).split("/")[5]                 # /usr/share/fonts/truetype/<folder>/...
    return APT.get(d) or (d if d.startswith("fonts-") else f"fonts-{d}")


def from_npm(name, letters):
    """The part of @fontsource/<name> that covers the script best."""
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["npm", "pack", "--silent", f"@fontsource/{name}"], cwd=d, check=True, capture_output=True)
        with tarfile.open(glob.glob(f"{d}/*.tgz")[0]) as t:
            files = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.name.endswith("-400-normal.woff2")}
    fonts = [TTFont(io.BytesIO(b)) for n, b in files.items() if not n.split("/")[-1][len(name) + 1:].removesuffix("-400-normal.woff2") in SKIP]
    return max(fonts, key=lambda f: len(set(letters) & {chr(u) for u in f.getBestCmap()}))


def get(name, letters):
    out = f"{qa.NPM}{name}.ttf"
    if os.path.exists(out):
        return
    if name in PACKAGED:
        f = TTFont(PACKAGED[name][1], fontNumber=0)
    elif name in SOURCES:
        url, _, inside = SOURCES[name].partition("!"); data = download(url)
        f = TTFont(io.BytesIO(zipfile.ZipFile(io.BytesIO(data)).read(inside) if inside else data))
    else:
        f = from_npm(name, letters)
    f.flavor = None; f.save(out + ".part"); os.replace(out + ".part", out)


def needs(script):
    """(system packages, {font name: letters}, Noto files under /usr/share/fonts/truetype) for one script."""
    cfg = qa.config(script); apt, npm, noto = set(), {}, []
    for p in cfg.get("every_trusted", cfg["trusted"]):
        if p.startswith(qa.NPM):
            n = os.path.basename(p)[:-4]; npm[n] = [c for c in cfg.get("letters", ()) if len(c) == 1]
            if n in PACKAGED:
                apt.add(PACKAGED[n][0])
        else:
            own = os.path.basename(p) in FILES; apt.update(() if own else package(p).split()); noto += [p] if own or "/noto/" in p else []
    if cfg.get("ocr"):
        apt.update({"tesseract-ocr", *(f"tesseract-ocr-{l.replace('_', '-')}" for l in cfg["ocr"].lower().split("+"))})
    w = cfg.get("words", "")
    if w.startswith("aspell:"):
        apt.update({"aspell", f"aspell-{w[7:]}"})
    elif "/hunspell/" in w:
        apt.add("hunspell-" + os.path.basename(w).split(".")[0].split("_")[0])
    if cfg.get("charts"):                                  # pdftotext
        apt.add("poppler-utils")
    return apt, npm, noto


def main(scripts):
    apt, npm, noto = set(), {}, []
    for s in scripts:
        a, n, o = needs(s); apt |= a; npm |= n; noto += o
    if apt and any(subprocess.run(["dpkg", "-s", p], capture_output=True).returncode for p in apt):
        root = [] if os.geteuid() == 0 else ["sudo"]
        subprocess.run([*root, "apt-get", "update", "-qq"], check=True)
        subprocess.run([*root, "env", "DEBIAN_FRONTEND=noninteractive", "apt-get", "install", "-y", "-qq", "--no-install-recommends", *sorted(apt)], check=True, stdout=subprocess.DEVNULL)
    os.makedirs(qa.NPM, exist_ok=True)
    for p in noto:                                          # newer than the packaged set: take the published file
        n = os.path.basename(p)
        if not os.path.exists(p):
            try:
                url, _, number = (FILES.get(n) or NOTO.format(n.removesuffix("-Regular.ttf"))).partition("#"); data = download(url)
            except OSError as e:
                print(f"could not fetch {n}: {e}", file=sys.stderr); continue
            with tempfile.NamedTemporaryFile() as t:
                if number:
                    TTFont(io.BytesIO(data), fontNumber=int(number)).save(t.name)
                else:
                    t.write(data); t.flush()
                subprocess.run([*([] if os.geteuid() == 0 else ["sudo"]), "install", "-Dm644", t.name, p], check=True)
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for n, r in [(n, pool.submit(get, n, l)) for n, l in npm.items()]:
            try:
                r.result()
            except Exception as e:                          # the check that needs it says so
                print(f"could not fetch {n}: {type(e).__name__} {str(e)[:120]}", file=sys.stderr)
    for s in scripts:                                       # rare Chinese is compared with Unicode's own charts
        if qa.config(s).get("charts"):
            subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "han_charts.py"), s])
    gone = sorted({os.path.basename(p) for s in scripts for p in (lambda c: c.get("every_trusted", c["trusted"]))(qa.config(s)) if not os.path.exists(p)})
    print("fetched: " + ("everything" if not gone else "all but " + ", ".join(gone)))
    return bool(gone)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
