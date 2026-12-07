---
name: explain-paper
description: "The pitch→IMRAD→delta structure for explaining a paper or method (讲解论文/介绍方法), with inline-SVG diagrams, and its siblings for our own work: report-progress (a progress report that conveys one message with clear logic), report-framework (a whole-system-at-a-glance report: one sentence, numbered diagrams, owners and order), and review-progress-report (a clean-reader review). Use when the user types /explain-paper, asks to explain/introduce/summarize a paper or technique, writes method entries in survey / related-work / deep-dive docs, asks for a progress / status / meeting report, a framework / architecture / overview report of a system, or to review one."
---
# explain-paper

The content lives in this folder's `explain-paper.md` (the writing guide) and `diagrams.md` (how to draw
diagrams as inline SVG, including the hub diagram 架构 + 流转); `tools/svgkit.py` generates the SVG and
`examples/hub_example.py` is a full hub diagram to copy from. This file is the loader.

## Settings (environment variables, all optional)
- `EXPLAIN_PAPER_NOTES_DIR` — where paper notes are written. Unset: ask the user once where to save, and
  suggest `./paper-reading/` in the current project.
- `EXPLAIN_PAPER_LANG` — language of the notes (e.g. `zh`, `en`). Unset: the language the user writes in.
  Technical terms, method names and metric names always stay in English.

## Actions
- **(default) apply** — read `explain-paper.md` and apply it to the task at hand; read `diagrams.md` before
  drawing any diagram. The notes are the single source of truth; don't improvise around them.
- `report-progress [project or topic]` — write a progress report of our own work for a meeting. Follow the
  **report-progress** section of `explain-paper.md`: first settle the message and its logic chain with the user
  (or reflect it from what was done and show it for correction), then build the report as a TL;DR headline plus
  row blocks of diagrams, histograms and images. **Creation always includes one `review-progress-report`
  pass** (run it yourself, fix what it finds) before the report is handed over.
- `report-framework [system or topic]` — a framework report: how a system is built and how work flows through
  it, so a reader can place themselves after one pass. Follow the **report-framework** section of
  `explain-paper.md`: settle the frame from sources, then one sentence + reading guide
  + numbered diagrams (hub first — `1 · 架构 + 流转：一切围绕「X」` per the hub section of `diagrams.md` —
  one claim each, one color per category) + owners/order table + short rules.
  Creation includes one `review-progress-report` pass.
- `review-progress-report <report file or link>` — runs automatically once when `report-progress` creates a
  report; after that, on later revisions, **suggest it to the user in one line when it looks needed** (the
  story or structure changed, new blocks or terms were added) and run it only when they say so or call it.
  It spawns a **clean subagent** (fresh context, given only the
  report, never our notes or conclusions) that reads it as a first-time audience and raises questions the way
  the user does; fix what it finds and repeat until no blocking question is left. Brief and loop are in the
  **review-progress-report** section of `explain-paper.md`.
- `update "<content>"` — fold new findings / corrections / tuning into `explain-paper.md` (or `diagrams.md`):
  merge + dedupe, bounded update — **don't blind-append**. Keep it lean and reader-first (conclusion →
  evidence → reference).
- `note "…"` — append an ephemeral line to `log.md` in this folder (a gotcha hit while applying it).
- `reflect` — fold `log.md` into `explain-paper.md` / `diagrams.md`, then empty `log.md`.
- `help` — this menu.
