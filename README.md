# Deckinstinct

**An Agent Skill for presentations that look designed, not filled in.**

A deck should look different when its job changes. A hero number needs scale and silence. Two results that must be compared need equal treatment. The same rulebook guides both; no slide template is selected.

## Use it

Point a skill-capable agent to this repository's `SKILL.md`, or copy the **`deckinstinct` folder** into a skill directory supported by your agent. For example, in a Codex project you can place it at `.agents/skills/deckinstinct/` with `SKILL.md` and `references/` inside. Restart or refresh the agent if it does not discover the new skill.

Try:

> Use deckinstinct to make a six-slide 16:9 PDF for an A2 English classroom. Explain how Kazakhstan and China move goods by rail. Confirm the brief with me before drafting. Make it easy to present, not an essay. Keep numbers sourced and photos distinct.

The agent asks one missing question at a time, sets a direction, sources assets and renders a PDF. The skill does not require any API key. It needs a PDF-capable host, and network access if the assets are not available locally. Codex with image generation can create original art; without image generation, the agent sources and embeds licensed art. It doesn't draw faux decorative illustrations as a fallback. Every page requires a subject-specific illustration and a creative composition, including pages with evidence charts or source credits.

## What the agent reads

- [Design graph](references/patterns.json): 20 conditional decisions, their exceptions, and links to evidence from 30 Pinterest previews. Each preview is reference only, not a licensed asset or a claim that we read the complete deck.
- [Brief](references/brief.md), [art direction](references/art-direction.md), [asset sources](references/assets.md), [typography](references/typography.md), and [rendered review](references/review.md).
- [Rail-freight demo](examples/rail-freight/): the same three slides, facts, assets, typography and renderer, composed two ways for inspection. Variant C incorporates reviewer feedback and adds a sourced comparison, so it is not part of A/B. This is an authored demonstration, **not** evidence of independent agent performance.

## Test it

Run `python -m unittest discover -s tests -v` for schema and link checks. [Demo instructions](examples/rail-freight/README.md) reproduce both PDFs. For a real agent evaluation, run two clean sessions with the same brief, asset pool, model, tooling and time budget; enable the skill in just one. Compare rendered PDFs before revealing which run used the skill. Report preference and edits until approval, not a score assigned by the author. Repeat on a new topic before generalizing.

## Maintain it

The public workflow only creates decks. Users' requests do not update the graph. The repository owner reviews changes: give each new pattern a stable ID, condition, design decision, counterexample or exception, and reproducible evidence. No copied Pinterest images or user materials go into the repository.

Code and original guidance are MIT-licensed. The demo references third-party assets under their own terms and does not bundle those binaries in this repo.
