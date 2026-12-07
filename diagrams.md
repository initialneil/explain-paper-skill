# diagrams — inline SVG in markdown notes

Inline `<svg>` is the **portable** way to put a box-and-arrow / flow / matrix diagram in a note: it renders
in Reading + Live Preview, needs no external file, and **survives vault sync + Obsidian restart** — unlike an
`<iframe>` to a local `.html` (machine-specific `app://` URL). Cost: you hand-place
everything in a fixed coordinate space; SVG text doesn't reflow. So use SVG for **diagrams**, markdown for
**tables/prose**.

## The rules that actually bite
- **No blank line inside `<svg>…</svg>`.** A blank line terminates the raw-HTML block (CommonMark) — the SVG
  truncates at the first blank line and the rest is sanitized away (renders as a partial/empty box). Keep it
  contiguous; separate sections with `<!-- comments -->`, not blank lines. (Same rule as any inline HTML.)
- **`viewBox="0 0 W H"` + `width="100%"`** = responsive. But it renders at the **reading-column width**
  (~667px under default *Readable line length*), not the full pane, and height follows the viewBox aspect.
  Wider needs *Settings → Editor → Readable line length* off (or a CSS snippet).
- **Theme-adapt with Obsidian CSS variables, each with a fallback**, don't hardcode a dark background:
  `style="fill:var(--text-normal, #222)"`, `var(--text-muted, #666)`, `var(--background-primary, #fff)`,
  `var(--background-modifier-border, #ccc)`, `var(--interactive-accent, #7c5cff)`,
  `var(--color-red|green|blue|yellow|purple|orange, <hex>)`. A hardcoded dark `fill="#161a22"` looks fine in dark
  mode but like a **black slab in light mode**. Put the colors in `style="…"` (not bare `fill=` attributes) and
  always give the fallback: Obsidian uses the theme variable, everything else (VS Code preview, a browser, a
  `.svg` file in a GitHub README) uses the fallback. See `examples/dmd2-diagram.svg`.
- **Unique ids per note.** `<marker>`/`<filter>`/`<linearGradient>` ids are note-global — two SVGs both using
  `id="arr"` collide. Suffix them (`arr1`, `m2`, `blurA`).
- **Arrowheads** = define once, reuse: `<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5"
  markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z"/></marker></defs>`
  then `marker-end="url(#arr)"` on a `<line>`/`<path>`.
- **Text doesn't wrap.** `<text x y text-anchor="middle">`; multi-line = multiple `<text>` or `<tspan>` with
  manual `y` steps. Keep labels short; long paragraphs belong in markdown, not SVG. Unicode/中文 is fine
  (the note is UTF-8; no charset issue since it's inline, unlike the iframe case).
- **Rounded box:** `<rect x y width height rx="8" fill="…" stroke="…" stroke-width="1.5"/>`.

## Recipe for a flow diagram (boxes + arrows + fork)
1. Pick a `viewBox` grid (e.g. `0 0 1160 770`); lay rows at fixed `y`, columns at fixed `x`.
2. Each node = `<rect rx>` + centered `<text>` (+ a second smaller `<text>` line for a subtitle).
3. Connect with `<line>`/`<path>` + `marker-end`. A fork = one line splitting to two child `x`.
4. Encode state by color: frozen = blue-ish var, trainable = accent/orange, loss = red dashed
   (`stroke-dasharray="5 3"`), output = green.
5. Legend = a small `<g>` of tiny `<rect>` swatches + `<text>`.

## The hub diagram（架构 + 流转）— the first diagram of a framework report

One picture shows **where things live and how one unit of work moves through them**, around **one idea**.
A reader who sees only this diagram can say what starts work, what the core does, what it chooses from, what it
writes, and how the system learns. Example: `examples/hub-diagram.svg` (code: `examples/hub_example.py`).

**Mindset**
- **Name the one idea first.** Title = `<system> · 架构 + 流转：一切围绕「X」`. X is the step every request goes
  through (a build step, a router, a chain); if you cannot name X, the frame is not settled yet.
- **Architecture and flow in the same picture.** Boxes say where things live; arrows, read top-down, say how one
  request moves. Not two diagrams.
- **Everything is placed by its relation to X**, so position carries meaning before any text is read.
- **The rule people get wrong sits inside the hub** as a red dashed box (`A ≠ B：…`) with 3–5 bullets.
- **Choices are data, not prose**: what X selects is drawn as rows of `item + option chips`, the chosen option
  filled (`▸`). A reader sees the defaults and the alternatives at once.
- **Every arrow says what travels or when** (`每步写`, `读`, `结束`, `system prompt + 上下文`). An unlabelled arrow
  is a question the reader has to ask.
- **Feedback loops go around the outside**, dashed, in the color of what they change, back into the layer they
  change (learning, interrupts, operator decisions). The inside stays the forward path.

**Zones (a 1200 × ~1250 grid)**

| Zone | What goes there | Look |
|---|---|---|
| Top row | Triggers — every way work starts — joined by one bus line, one entry arrow labelled with the condition | purple pills |
| Left column | Inputs / layers that combine into what X uses, stacked top-down, ending in a `= result` box | boxes + down arrows |
| Center | The hub X: thickest border, accent color, numbered steps ①②③ inside, red dashed rule box | 410 × 384 |
| Right column | What X selects from: 6–10 rows of `item  [chosen ▸] [option] [option]` | mono names + chips |
| Under the hub | The execution loop in a dashed frame (pills in a cycle), then the guard it must pass (red box) | dashed frame |
| Right bottom | What feeds the items (rules, templates) and the outputs/stores the loop writes, arrows fanning out | colored boxes |
| Left bottom | Records, memory, review: what each step writes and reads, two-way arrows where both | cyan / green boxes |
| Bottom band | The operator / system / shared side, full width, dashed frame: its duties, its limits (red), its console | yellow frame |

**Grammar** (same in every diagram of the document): one color per category — trigger purple, core accent,
store green, config/eval/operator yellow, sub-system/tool orange, surface blue, records cyan, rule/limit red
dashed. A box = bold title + 2–4 short muted lines, never a paragraph. Section marks (`③`, `⑤ 图`) link a box to
the section of the doc that owns it. Secondary diagrams fold away.

**Process**
1. Write the frame first (report-framework §1): the one sentence, 4–8 nouns, the flow, the states, owners.
2. Assign every noun to a zone. Something that fits no zone is either not part of this picture or the frame is wrong.
3. Draw with `tools/svgkit.py` (box · pill · chip · path on fixed coordinates; `tw()` sizes boxes for CJK and
   Latin text); keep the generator next to the note so the diagram is regenerated, never hand-patched.
4. Render and look (light and dark): no overlapping text, every arrow lands on a box edge, every arrow labelled,
   loops do not cross the center.

## Tooling: `tools/svgkit.py`
Hand-placing 150 elements is error-prone; generate them. `SVG(uid, w, h)` then `box / pill / chip / path /
text`, `render()`; `write_into_note(note, name, svg)` replaces the block between `<!-- BEGIN svg-<name> -->` and
`<!-- END svg-<name> -->` in the note; `preview_html(out, [svg…])` writes a page to look at. Output follows the
rules above (one element per line, theme variables with fallbacks, uid-prefixed marker ids).

## When NOT to use SVG
- **Tabular data → markdown table** (renders natively, aligns in source; don't draw a table in SVG).
- **Prose / bullet lists → markdown.**
- **Big existing HTML doc / needs JS interaction → keep the `.html`, link "open in browser"** (inline HTML
  can't run JS; iframe only if single-machine).

## Verify live (don't eyeball the source)
Open the rendered note and look at it, in light and dark mode. With the Obsidian CLI: `obsidian eval` to count
the rendered child tags (group `svg.querySelectorAll('*')` by `tagName` — they stop exactly at a stray blank
line), then `obsidian dev:screenshot`. Without it: save the `<svg>` as a `.svg` file and open it in a browser
(or `rsvg-convert -o out.png file.svg`). A truncated diagram = a blank line inside; a black slab in light mode
= a hardcoded dark fill; overlapping text = a box too small for its label.
