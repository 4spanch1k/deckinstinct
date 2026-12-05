---
name: deckinstinct
description: Create or redesign polished presentation decks and slide PDFs. Use for pitches, lectures, portfolios, proposals, and reports that need a coherent visual direction, substantive illustrations, and rendered design review instead of a fixed slide template.
---

# Deckinstinct

Make a presentation, not a filled theme. The repository is read-only at runtime: maintainers curate design patterns in Git; requests do not change them.

1. **Agree on the brief.** Follow [brief.md](references/brief.md). Ask one missing question at a time, then confirm the audience, outcome, and usage when they were not already agreed. Draft provisional directions while gathering answers; do not silently commit to an ambiguous topic.
2. **Outline the argument.** Write the one sentence this deck should leave behind. For each slide, identify what the audience must notice first, then what evidence or action comes next. Separate speaker notes from slide copy if requested. Do not invent data or present a mock example as evidence.
3. **Compose rather than pick a template.** Read [patterns.json](references/patterns.json) locally. Select rules by intent and constraints, not by topic keyword alone. Set title, reading and numeric type roles, an accent and neutral colors, a common baseline/grid and image treatment for this deck. Sketch at least two directions for the pivotal slide. Prefer the option that makes the message legible while adding a sense of character. Vary scale, composition and density between slides. Patterns are suggestions with exceptions, not layout IDs to render. See [art-direction.md](references/art-direction.md).
4. **Acquire real visuals.** Read [assets.md](references/assets.md). If a visual is necessary and image generation is unavailable, find, verify, download and embed an existing licensed image or vector. Never replace it with an invented decorative SVG or ship a placeholder. If generation is available (e.g. in Codex), use it for a purpose-made editorial scene when it serves the brief. Use actual data and native drawing for charts and diagrams. If a necessary visual cannot be sourced, state what is missing or get approval for a meaningful alternative. A numbers slide may be better without an illustration.
5. **Render and inspect.** Follow [review.md](references/review.md). Make a 16:9 PDF with selectable text unless a different format was requested. Use the renderer available in the host: the skill does not require a hosted API, a particular slide library, or a network connection if suitable assets and fonts are supplied locally. Inspect every exported page and fix visual defects before delivery. Ship the PDF and any requested editable source; keep credits and evidence discoverable.

