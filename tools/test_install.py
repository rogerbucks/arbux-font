"""Install the release's TrueType fonts on this computer and ask the system to use each one. The Release workflow runs it on a Mac and on Windows.

    python tools/test_install.py <folder with the zips>

It leaves the fonts installed, so don't run it on your own computer. A font passes when the system lists its family, opens that very font by name
(not a stand-in), and draws one of its letters. Each font's letter is the first that has an outline.
"""
import ctypes, glob, os, shutil, sys, tempfile, time, zipfile
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont


def unpack(folder):
    """The fonts to install: the variable ones of the TTF zip, the colour font, and all previews."""
    out = tempfile.mkdtemp(); found = []
    for z in glob.glob(f"{folder}/*-TTF.zip") + glob.glob(f"{folder}/*-Preview-*.zip"):
        with zipfile.ZipFile(z) as f:
            f.extractall(out, [n for n in f.namelist() if n.endswith(".ttf") and "/static/" not in n])
    for p in sorted(glob.glob(f"{out}/**/*.ttf", recursive=True)):
        f = TTFont(p, lazy=True); gs, name = f.getGlyphSet(), f["name"].getDebugName
        for u, g in sorted(f.getBestCmap().items()):
            pen = BoundsPen(gs); gs[g].draw(pen)
            if u > 0x20 and pen.bounds:
                break
        else:
            sys.exit(f"{p}: no letter with an outline")
        found.append(dict(path=p, family=name(16) or name(1), ps=name(6), italic=bool(f["OS/2"].fsSelection & 1), char=chr(u), glyph=f.getGlyphID(g), size=os.path.getsize(p)))
    return found


def windows(fonts):
    from ctypes import wintypes as w
    gdi, user = ctypes.WinDLL("gdi32"), ctypes.WinDLL("user32")
    gdi.CreateFontW.restype = gdi.SelectObject.restype = gdi.CreateCompatibleDC.restype = w.HANDLE
    gdi.CreateFontW.argtypes = [ctypes.c_int] * 5 + [w.DWORD] * 8 + [w.LPCWSTR]
    gdi.CreateCompatibleDC.argtypes = [w.HANDLE]; gdi.SelectObject.argtypes = [w.HANDLE, w.HANDLE]; gdi.DeleteObject.argtypes = [w.HANDLE]
    gdi.GetTextFaceW.argtypes = [w.HANDLE, ctypes.c_int, w.LPWSTR]
    gdi.GetFontData.argtypes = [w.HANDLE, w.DWORD, w.DWORD, ctypes.c_void_p, w.DWORD]; gdi.GetFontData.restype = w.DWORD
    gdi.GetGlyphOutlineW.argtypes = [w.HANDLE, w.UINT, w.UINT, ctypes.c_void_p, w.DWORD, ctypes.c_void_p, ctypes.c_void_p]; gdi.GetGlyphOutlineW.restype = w.DWORD
    gdi.AddFontResourceW.argtypes = [w.LPCWSTR]
    import winreg
    home = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts"); os.makedirs(home, exist_ok=True); bad = []
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows NT\CurrentVersion\Fonts") as key:      # what "Install" does for one user
        for f in fonts:
            to = shutil.copy(f["path"], home); winreg.SetValueEx(key, f"{f['ps']} (TrueType)", 0, winreg.REG_SZ, to)
            if not gdi.AddFontResourceW(to):
                bad.append(f"{f['ps']}: Windows refuses the file")
    user.SendMessageTimeoutW(0xFFFF, 0x001D, 0, 0, 2, 1000, None)
    dc = gdi.CreateCompatibleDC(None)
    for f in fonts:
        h = gdi.CreateFontW(-200, 0, 0, 0, 400, f["italic"], 0, 0, 1, 0, 0, 0, 0, f["family"]); gdi.SelectObject(dc, h)
        face = ctypes.create_unicode_buffer(64); gdi.GetTextFaceW(dc, 64, face)
        if face.value != f["family"]:
            bad.append(f"{f['ps']}: Windows opens {face.value!r} for it")
        elif (n := gdi.GetFontData(dc, 0, 0, None, 0)) != f["size"]:      # the size of the file behind the font
            bad.append(f"{f['ps']}: Windows holds {n} bytes, the file has {f['size']}")
        else:
            metrics, same = (ctypes.c_byte * 64)(), (ctypes.c_int16 * 8)(0, 1, 0, 0, 0, 0, 0, 1)      # the identity matrix, as fixed-point numbers
            if gdi.GetGlyphOutlineW(dc, f["glyph"], 2 | 0x80, metrics, 0, None, same) in (0, 0xFFFFFFFF):
                bad.append(f"{f['ps']}: Windows doesn't draw U+{ord(f['char']):04X}")
        gdi.DeleteObject(gdi.SelectObject(dc, gdi.CreateFontW(-10, 0, 0, 0, 400, 0, 0, 0, 1, 0, 0, 0, 0, "Arial")))
    return bad


def numbers(x):
    """Every number in a rectangle, however the Mac's Python bridge nests it."""
    return [] if x is None else [x] if isinstance(x, (int, float)) else [n for y in x for n in numbers(y)]


def mac(fonts):
    import CoreText as ct
    home = os.path.expanduser("~/Library/Fonts"); os.makedirs(home, exist_ok=True); bad = []
    for f in fonts:
        shutil.copy(f["path"], home)                                       # what Font Book does for one user
    for _ in range(60):                                                    # the system notices new files by itself
        listed = set(ct.CTFontManagerCopyAvailableFontFamilyNames())
        if all(f["family"] in listed for f in fonts):
            break
        time.sleep(1)
    for f in fonts:
        font = ct.CTFontCreateWithName(f["ps"], 200, None)
        if f["family"] not in listed:
            bad.append(f"{f['ps']}: the Mac doesn't list {f['family']!r}")
        elif ct.CTFontCopyPostScriptName(font) != f["ps"]:
            bad.append(f"{f['ps']}: the Mac opens {ct.CTFontCopyPostScriptName(font)!r} for it")
        else:
            units = len(f["char"].encode("utf-16-le")) // 2; ok, glyphs = ct.CTFontGetGlyphsForCharacters(font, f["char"], None, units)
            box = ct.CTFontGetBoundingRectsForGlyphs(font, 0, glyphs[:1], None, 1) if ok else None
            if not ok or glyphs[0] != f["glyph"] or not any(numbers(box)):
                bad.append(f"{f['ps']}: the Mac doesn't draw U+{ord(f['char']):04X}")
    return bad


def main(folder):
    fonts = unpack(folder)
    if len(fonts) < 200:                                                   # 8 main fonts and 195 previews on 2026-12-27
        sys.exit(f"only {len(fonts)} fonts found in {folder}")
    bad = {"win32": windows, "darwin": mac}[sys.platform](fonts)
    print("\n".join(bad)); print(f"{len(fonts) - len(bad)} of {len(fonts)} fonts installed and drew a letter")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
