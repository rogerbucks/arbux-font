"""Prepare the other fonts compared in the Book tab in build/options/<id>/: trial fonts (book_text.OPTIONS entries
with "shapes") and earlier releases (entries with "commit").
They are for comparing only: nothing here changes the released fonts.

    python3 tools/book_options.py          # all of them, upright and italic, side by side
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book_text


def build(option, italic):
    import build_var
    shapes = next(o for o in book_text.OPTIONS if o["id"] == option)["shapes"]
    build_var.OUT = f"{book_text.TRIALS}/{option}"
    os.makedirs(f"{build_var.OUT}/masters", exist_ok=True)
    for opsz, change in shapes.items():
        build_var.OPSZ[opsz] = dict(build_var.OPSZ[opsz], **change)
    build_var.main(italic)


def earlier(option):
    d = f"{book_text.TRIALS}/{option['id']}"
    os.makedirs(d, exist_ok=True)
    for path in book_text.option_fonts(option) + book_text.option_fonts(option, "Mono"):
        name = os.path.basename(path)
        font = subprocess.run(["git", "show", f"{option['commit']}:fonts/variable/{name}"], capture_output=True, check=True,
                              cwd=os.path.dirname(os.path.abspath(__file__))).stdout
        with open(path, "wb") as f:
            f.write(font)


def main():
    for o in book_text.OPTIONS:
        if "commit" in o:
            earlier(o)
    jobs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), o["id"], str(it)])
            for o in book_text.OPTIONS if "shapes" in o for it in (0, 1)]
    if any([j.wait() for j in jobs]):
        sys.exit("a trial font failed to build")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2] == "1") if len(sys.argv) > 1 else main()
