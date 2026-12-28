# Adding watches and groups

Read `tools/RULES.md` (drawing rules) and `vocab.json` first. Look at a finished watch that resembles yours: its `front.svg`, `model.py`, `watch.json` and `sheet.png`.

## A new watch, in eight steps

1. **Propose.** Add a line to `backlog.md`: maker, model, the exact version to draw, why it belongs, and which lists or collections it joins. The owner of the atlas approves each batch.
2. **Start.** `python3 tools/new_watch.py "Maker" "Model" 1969 chronograph`. This makes `watches/NNN/` with the next free number. The number never changes.
3. **Research.** Find straight photos of the front, the back and the side of that exact version, and its width and thickness. Note every page in `sources`. A photo for the site must have a free licence (Creative Commons or public domain) with author and link; otherwise leave `photo` empty.
4. **Draw the front** in `front.svg` (200 x 280 units, dial centre at 100,140). Shape and proportions first, then ring, dial, markers, hands, crown, band. Flat fills, outline #15171c. No logos and no trademarked names (maker, model): plain bars where those stood. Other text may stay when it is readable and helps to recognise the watch. Keep every shape that sets this watch apart from its lookalikes.
5. **Model and views.** Write `model.py` with `watches/kit.py` (see `python3 watches/kit.py list N`) and draw `back.svg`. `cd watches && python3 NNN/model.py` writes `sheet.png`: look at every view. Then `python3 tools/turn.py N` writes the turn views.
6. **Describe.** Fill `watch.json`: `type`, `tagline`, `version`, `drawn`, `summary`, three `identify` points, `facts`, `parts` with positions (`python3 tools/hotspots.py N` shows them), `traits` from `vocab.json`, `specs` with source numbers, an 80 to 150 word `story`, 1 to 5 `lookalikes` (and add the new watch to its closest relative as well), `price` with date.
7. **Review.** `python3 tools/check.py N` must print ok. Then someone who did not draw the watch compares every view with the photos, checks each fact against its source, and fills `review`. Faults go back to step 4, 5 or 6. A watch with an open fault is not published.
8. **Build and publish.** Add the watch to the lists it joins in `groups/`. `python3 tools/build.py`, look at its page, commit, push to `main`. Checked work goes live without asking the owner first.

### Batches with agents

- One agent takes at most ten watches. At most five agents use the browser at once.
- The reviewer is never the agent that drew the watch.
- Give each agent this file, `RULES.md`, the list of its watches, and nothing drawn by others for the same watches.
- Afterwards look at all sheets together in one contact sheet before building.

## A new group

Every group is one file in `groups/`:

```
{"slug": "top-25-dive", "kind": "list", "name": "Top 25 dive watches", "text": "One line on what it is.", "watches": [1, 18, 38]}
```

- `kind` is `list` (ordered, the order is the rank) or `collection` (no order).
- Groups by type, maker, decade, country, case shape, band, movement, feature and family are made automatically by `tools/build.py` from each watch's `traits`, `family` and `collections`. They need no file.
- For a new collection that should be set per watch, add the word to `"collections"` in `vocab.json` and list it in the `collections` of each watch it applies to.
- For a new trait or feature, add the word to `vocab.json`, set it on every watch it applies to, and run `python3 tools/check.py`.
- A family is two or more watches with the same `family` value.

## Year and drawn version

Two fields, shown side by side at the top of every page:

- `year`: when the model line in the title began ("Model since 1972").
- `drawn`: `{"what": "ref. 15202ST", "when": "2000 to 2021"}`: the exact version in the drawing and when it was made. Leave `when` empty if no source gives it. Never guess.

If the title names a reference, `year` is the start of that reference.

## Overlay before the second reader

Before a front goes to the second reader, lay it over at least one straight photo with `tools/builder/overlay.py` (see `tools/builder/README.md`). Correct what is really wrong, and write what stays different, and why, in `review.open`.

## Drawing with the builder

New watches start with `python3 tools/builder/new_spec.py NNN <example>` (examples in `tools/builder/README.md`). The builder refuses a part until its numbers name a photo. Every part names the photo its numbers come from. Use `like:` only when a photo shows that the parts really are the same: the gold Black Bay shares its case with the steel one, but not its bracelet.
