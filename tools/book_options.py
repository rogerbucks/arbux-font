"""Build the trial fonts compared in the Book tab (book_text.OPTIONS entries with "shapes") into build/options/<id>/.
They are for comparing only: nothing here changes the released fonts.

    python3 tools/book_options.py          # every trial font, upright and italic, side by side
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


def main():
    jobs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), o["id"], str(it)])
            for o in book_text.OPTIONS if "shapes" in o for it in (0, 1)]
    if any([j.wait() for j in jobs]):
        sys.exit("a trial font failed to build")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2] == "1") if len(sys.argv) > 1 else main()
