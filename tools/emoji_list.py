"""The list of emoji that Arbux Colour must draw: tools/colour_emoji.txt, from Unicode's own emoji-test.txt.

    python3 tools/emoji_list.py --newer      # does unicode.org have emoji that the list lacks? A warning, on GitHub too
    python3 tools/emoji_list.py --update     # write the list again from the newest Unicode

After an update, tools/qa_colour.py fails and names every new emoji until it is drawn.
"""
import argparse, re, urllib.request
from build_colour import LIST, VS16, wanted

SITE = "https://www.unicode.org/Public/UCD/latest/emoji/emoji-test.txt"
GROUPS = {"Smileys & Emotion": "smileys", "People & Body": "people", "Animals & Nature": "nature", "Food & Drink": "food", "Travel & Places": "travel",
          "Activities": "activities", "Objects": "objects", "Symbols": "symbols", "Flags": "flags"}
HEAD = "# Every emoji of Unicode {} recommended for general use, without U+FE0F: code points;group;name.\n" \
       "# From Unicode's emoji-test.txt, written by tools/emoji_list.py --update. The five skin-tone characters alone are left out.\n"


def version():
    """The Unicode version of the list, such as 18.0."""
    with open(LIST, encoding="utf-8") as f:
        return re.search(r"Unicode (\d+\.\d+)", f.readline())[1]


def newest():
    """(version, {code points without U+FE0F: (group, name)}) from unicode.org."""
    with urllib.request.urlopen(SITE, timeout=60) as r:
        page = r.read().decode()
    out, group = {}, None
    for line in page.splitlines():
        if line.startswith("# group: "):
            group = GROUPS.get(line[9:].strip())            # None for the skin tones and hair parts
        elif group and (m := re.match(r"([0-9A-F ]+?) *; fully-qualified +# \S+ E[\d.]+ (.+)", line)):
            out[tuple(c for c in (int(x, 16) for x in m[1].split()) if c != VS16)] = (group, m[2])
    return re.search(r"^# Version: (\d+\.\d+)", page, re.M)[1], out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--newer", action="store_true"); ap.add_argument("--update", action="store_true")
    args = ap.parse_args()
    if not (args.newer or args.update):
        ap.error("choose --newer or --update")
    now, emoji = newest(); new = [(c, n) for c, (_, n) in emoji.items() if c not in wanted()]
    print(f"list: Unicode {version()}, unicode.org: Unicode {now}, {len(new)} new emoji")
    print("\n".join(f"  {''.join(map(chr, c))} {' '.join(f'{x:04X}' for x in c)} {n}" for c, n in new))
    if args.update:
        with open(LIST, "w", encoding="utf-8") as f:
            f.write(HEAD.format(now) + "".join(f"{' '.join(f'{x:04X}' for x in c)};{g};{n}\n" for c, (g, n) in emoji.items()))
    elif new:
        print("::warning title=New emoji::Run: python3 tools/emoji_list.py --update, then draw the emoji that tools/qa_colour.py names")


if __name__ == "__main__":
    main()
