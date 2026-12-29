---
name: add-watch
description: Add a new watch to Watch Atlas, from research to a checked page. Use when asked to add, draw or include a watch, or to work through backlog.md.
argument-hint: "<maker> <model> [year] [version to draw]"
---

# Add a watch to Watch Atlas

Watch to add: $ARGUMENTS

If no watch is named above, ask which one, or offer the open lines in `backlog.md`.

The full process is in [tools/ADD_WATCH.md](../../../tools/ADD_WATCH.md) and the drawing rules are in [tools/RULES.md](../../../tools/RULES.md). Read both in full before drawing; this file only sets the order and the stops.

## What the owner cares about

These came from many rounds of corrections. A watch that breaks one is not done.

- **Simplified, never wrong.** Leave detail out, but the case shape, the hand shapes, the marker layout, the sub-dial and date positions, and the button positions and angles must match the real watch.
- **Never simplify away what tells this watch apart.** A dial pattern, a ring profile, a case facet, a cut-out or an engraved pattern is drawn when it helps tell this watch from its lookalikes, however small. Put the drawing next to its closest lookalike before calling it done.
- **No logos and no trademarked names** (maker, model, collection) in any drawing. Other text is allowed: numbers, scales and descriptive words are drawn when readable and when they help to recognise the watch.
- **No awkward gaps** where a name or logo was removed. Rebalance the dial, or use plain bars where the names stood.
- **The band visibly connects to the case** in every view, and never passes behind the place it attaches to.
- **Leather has texture but no sheen.**
- **Descriptions are detailed**, because they also serve people who cannot see the drawing.
- Draw one exact version of the watch, and say which one in `version` and, in short, in `drawn`. `year` is when the model line began, never the year of the drawn version.

## Steps

1. **Check it is new.** Search `watches/*/watch.json` for the maker and model. If it exists, stop and say so. If a close relative exists, plan to share its `family` value and to list each as a lookalike of the other.
2. **Propose.** Add the line to `backlog.md`: maker, model, exact version, why it belongs, which lists or collections it joins.
3. **Start.** `python3 tools/new_watch.py "Maker" "Model" 1969 chronograph` makes `watches/NNN/` with the next free number. That number never changes.
4. **Research.** Find straight photos of the front, back and side of that exact version, plus width and thickness. Put every page in `sources`. Only keep a `photo.jpg` with a free licence (Creative Commons or public domain), with author and link, that clearly shows this version. When in doubt, leave `photo` empty.
5. **Draw the front** in `front.svg`. Start from a finished watch that resembles this one (same case shape or type), not from a blank file.
6. **Model and views.** Write `model.py` with `watches/kit.py`, draw `back.svg`, run the model from `watches/` and look at every view in `sheet.png`. Then `python3 tools/turn.py N`.
7. **Describe.** Fill every field of `watch.json`; "What the page needs" in `tools/ADD_WATCH.md` explains `note`, `real`, `price` and the fixed rows of `parts`. Use only words from `vocab.json` for `traits`. Run `python3 tools/hotspots.py N` and look at where the part dots land.
8. **Check.** `python3 tools/check.py N` must print ok.
9. **Second look.** Start a fresh subagent that has not seen the drawing being made. Give it the folder, the two documents above and the photo links, and have it compare every view with the photos and each fact with its source. It measures the drawing against the photos and corrects what is wrong, then puts its findings in `review`. Look at every view yourself afterwards. If a back or side had to be estimated, say so in `views.basis` and in `review.open`.
10. **Build.** Add the watch to the lists it joins in `groups/`, then `python3 tools/build.py`.
11. **Publish and report.** Once steps 8 and 9 are done and no fault is open, commit and push to `main` without asking first; the push puts the site live. A watch that is unchecked or has an open fault is not pushed. Then report the live page (`https://watches.nomes.dev/#w-<slug>`), the sheet with all views, what is still uncertain, and which photo licence was used.

## Several watches at once

Follow "Batches with agents" in `tools/ADD_WATCH.md`: at most ten watches per agent, the reviewer is never the agent that drew the watch, and no agent sees another's drawings of the same watch.

## Adding a group or list

That is a single file in `groups/`; see "A new group" in `tools/ADD_WATCH.md`.

Draw with the builder: `python3 tools/builder/new_spec.py NNN <example>`, then replace every number in `spec.yaml` by one measured on photos of this watch. Lay the front over a straight photo with `tools/builder/overlay.py` before the second reader starts. Both are explained in `tools/builder/README.md`.
