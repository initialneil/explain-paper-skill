#!/usr/bin/env python3
"""svgkit — draw box-and-arrow diagrams as inline SVG for markdown notes (Obsidian-safe).

Every element is one non-empty line (a blank line inside <svg> truncates it in Obsidian). Colors are
Obsidian theme variables with fallbacks, so the same SVG follows the Obsidian theme and still renders in
a browser, VS Code preview or a GitHub README image.

    from svgkit import SVG, C
    s = SVG("hub1", 1200, 800)               # uid prefixes marker ids: unique per note
    s.box(20, 40, 300, 80, "Title", ["line 1", "line 2"], "store")
    s.pill(600, 60, 160, "trigger", "trigger")
    s.path("M320 80 H520", "a")              # color key from MK; marker-end by default
    svg = s.render()

    write_into_note(note_path, "hub", svg)   # replaces <!-- BEGIN svg-hub --> ... <!-- END svg-hub -->
    preview_html(out_html, [svg, ...])       # open in a browser to look at it
"""
import pathlib
import re
from xml.sax.saxutils import escape

# One color per category; use them the same way in every diagram of a document.
C = {
    "trigger": "var(--color-purple, #8e5cf7)",   # what starts work
    "runner": "var(--interactive-accent, #6c5ce7)",  # the core / hub
    "store": "var(--color-green, #2e9d5b)",      # stores, data, memory
    "eval": "var(--color-yellow, #d4a017)",      # config, evals, operator side
    "sub": "var(--color-orange, #e67e22)",       # sub-systems, tools, delegates
    "surface": "var(--color-blue, #2f80ed)",     # what the user sees
    "cyan": "var(--color-cyan, #1aa3b8)",        # records, logs, templates
    "red": "var(--color-red, #d64545)",          # rules, limits, warnings (dashed)
    "muted": "var(--text-muted, #6b6b6b)",
}
MK = {"m": "muted", "p": "trigger", "g": "store", "a": "runner", "y": "eval", "o": "sub", "b": "surface",
      "c": "cyan", "r": "red"}
TEXT = "var(--text-normal, #222)"
MUTED = "var(--text-muted, #6b6b6b)"
BG = "var(--background-primary, #ffffff)"
BG2 = "var(--background-secondary, #f5f6f8)"
BORDER = "var(--background-modifier-border, #d0d0d0)"
ON_ACCENT = "var(--text-on-accent, #ffffff)"
FONT = "var(--font-interface, -apple-system, 'PingFang SC', 'Noto Sans CJK SC', sans-serif)"
MONO = "var(--font-monospace, ui-monospace, Menlo, monospace)"


def tw(s, size):
    """Rough rendered text width (CJK = 1 em, Latin = 0.6 em) — size boxes and chips with it."""
    return sum(size if ord(ch) > 0x2E7F else size * 0.6 for ch in s)


class SVG:
    def __init__(self, uid, w, h, background=True):
        self.uid, self.w, self.h, self.out = uid, w, h, []
        if background:
            self.rect(0, 0, w, h, "none", fill=BG, rx=10, sw=0)

    def head(self):
        markers = [f'<marker id="{self.uid}{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
                   f'markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" '
                   f'style="fill:{C[v]}"/></marker>' for k, v in MK.items()]
        return [f'<svg viewBox="0 0 {self.w} {self.h}" width="100%" xmlns="http://www.w3.org/2000/svg" '
                f'style="font-family:{FONT}">', "<defs>", *markers, "</defs>"]

    def text(self, x, y, s, size=12, anchor="start", fill=TEXT, weight="normal", mono=False):
        fam = f";font-family:{MONO}" if mono else ""
        self.out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" '
                        f'font-weight="{weight}" style="fill:{fill}{fam}">{escape(s)}</text>')

    def rect(self, x, y, w, h, stroke, fill=BG2, rx=8, dash=None, sw=1.5):
        d = f";stroke-dasharray:{dash}" if dash else ""
        self.out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" '
                        f'style="fill:{fill};stroke:{stroke};stroke-width:{sw}{d}"/>')

    def box(self, x, y, w, h, title, subs=(), cat="surface", tsize=13.5, ssize=11.5, dash=None, step=15):
        """A component: colored border + left color bar, bold title, 2–4 short muted lines."""
        self.rect(x, y, w, h, C[cat], dash=dash)
        self.out.append(f'<rect x="{x}" y="{y + 6}" width="4" height="{h - 12}" rx="2" style="fill:{C[cat]}"/>')
        self.text(x + 14, y + 21, title, tsize, weight="bold")
        for i, s in enumerate(subs):
            self.text(x + 14, y + 39 + i * step, s, ssize, fill=MUTED)

    def pill(self, cx, cy, w, label, cat="runner", h=34, sub=None, dash=None):
        """A trigger, a state or a step: rounded ends, centered label (+ optional sub-label)."""
        self.rect(cx - w / 2, cy - h / 2, w, h, C[cat], rx=h / 2, dash=dash)
        if sub:
            self.text(cx, cy - 2, label, 12.5, "middle", weight="bold")
            self.text(cx, cy + 12, sub, 10.5, "middle", fill=MUTED)
        else:
            self.text(cx, cy + 4.5, label, 12.5, "middle", weight="bold")

    def chip(self, x, y, label, on=False):
        """An option; on=True fills it (the chosen one). Returns the x for the next chip."""
        w = tw(label, 11) + 14
        if on:
            self.rect(x, y, w, 22, C["runner"], fill=C["runner"], rx=11, sw=1)
            self.text(x + w / 2, y + 15, label, 11, "middle", fill=ON_ACCENT, weight="bold")
        else:
            self.rect(x, y, w, 22, BORDER, fill=BG, rx=11, sw=1)
            self.text(x + w / 2, y + 15, label, 11, "middle", fill=MUTED)
        return x + w + 6

    def path(self, d, col="m", dash=None, end=True, start=False, sw=1.4):
        """An arrow along an SVG path (M x y H x V y C ...); col is a key of MK."""
        ds = f";stroke-dasharray:{dash}" if dash else ""
        me = f' marker-end="url(#{self.uid}{col})"' if end else ""
        ms = f' marker-start="url(#{self.uid}{col})"' if start else ""
        self.out.append(f'<path d="{d}"{me}{ms} style="fill:none;stroke:{C[MK[col]]};stroke-width:{sw}{ds}"/>')

    def render(self):
        return "\n".join(self.head() + self.out + ["</svg>"])


def write_into_note(note, name, svg):
    """Replace the block between <!-- BEGIN svg-<name> --> and <!-- END svg-<name> --> in a note."""
    p = pathlib.Path(note)
    text = p.read_text()
    pat = re.compile(rf"(<!-- BEGIN svg-{name} -->\n)(?:.*?\n)?(<!-- END svg-{name} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"no <!-- BEGIN svg-{name} --> / <!-- END svg-{name} --> markers in {note}")
    p.write_text(pat.sub(lambda m: m.group(1) + svg + "\n" + m.group(2), text))


def preview_html(out, svgs, dark=False):
    """Write an HTML page with the diagrams, to look at them in a browser (light or dark)."""
    bg, fg = ("#1e1e1e", "#dcddde") if dark else ("#ffffff", "#222222")
    css = (f"body{{background:{bg};color:{fg};max-width:1240px;margin:20px auto}}"
           f":root{{--background-primary:{bg};--text-normal:{fg}}}")
    pathlib.Path(out).write_text(f"<!doctype html><meta charset='utf-8'><style>{css}</style>"
                                 + "<br>".join(svgs))
