"""Glyphs put together from drawn ones, after slimming: a turned, mirrored or smaller copy costs the font a few bytes and changes weight with its original.
They keep one width in every weight."""
import os
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent


class Made:
    def __init__(self, path):
        self.path, self.font = path, TTFont(path); self.glyf = self.font["glyf"]; self.order = list(self.font.getGlyphOrder()); self.new = []; self._box = {}

    def box(self, name):
        """Left, low, right and high edge of a drawn glyph in Regular, and its points."""
        if name not in self._box: g = self.glyf[name]; self._box[name] = (g.xMin, g.yMin, g.xMax, g.yMax, g.getCoordinates(self.glyf)[0]) if g.numberOfContours else (0, 0, 0, 0, [])
        return self._box[name]

    def put(self, name, advance, base=None, turn=((1, 0), (0, 1)), at=(0, 0)):
        """A glyph with this name: base with its points (x, y) moved to x * turn[0] + y * turn[1] + at, or a blank."""
        self.join(name, advance, [(base, turn, at)] if base else [])

    def join(self, name, advance, pieces):
        """A glyph of several (base, turn, at)."""
        g = Glyph(); g.numberOfContours = -1 if pieces else 0; g.components = []
        for base, turn, at in pieces:
            c = GlyphComponent(); c.glyphName = base; c.x, c.y = map(round, at); c.flags = 0x0002 | 0x1000; g.components.append(c)      # the move isn't scaled
            if turn != ((1, 0), (0, 1)): c.transform = [list(turn[0]), list(turn[1])]
        if not pieces: del g.components
        self.order.append(name); self.new.append(name); self.glyf.glyphs[name] = g; self.font["gvar"].variations[name] = []; self.font["hmtx"].metrics[name] = (advance, 0)

    def close(self):
        """Puts the new glyphs in the font's tables. Rules that use them can be added after this."""
        f, glyf, hm = self.font, self.glyf, self.font["hmtx"]; f.setGlyphOrder(self.order); glyf.glyphOrder = self.order
        if hasattr(glyf, "_reverseGlyphOrder"): del glyf._reverseGlyphOrder
        for n in self.new:
            g = glyf.glyphs[n]
            if g.numberOfContours: g.recalcBounds(glyf); hm.metrics[n] = (hm.metrics[n][0], g.xMin)
        if "HVAR" in f:
            hv = f["HVAR"].table
            if hv.AdvWidthMap is None: hv.AdvWidthMap = otTables.VarIdxMap(); hv.AdvWidthMap.mapping = {n: i for i, n in enumerate(self.order[:-len(self.new)])}
            hv.AdvWidthMap.mapping.update(dict.fromkeys(self.new, 0xFFFFFFFF))
        f["hhea"].numberOfHMetrics = len(self.order); f["maxp"].recalc(f); f["OS/2"].recalcAvgCharWidth(f); return f

    def save(self, woff2):
        f = self.font; f.save(self.path); f["post"].formatType = 3.0; f.flavor = "woff2"; f.save(woff2); return os.path.getsize(woff2)
