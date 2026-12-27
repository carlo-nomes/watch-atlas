# Watch builder

Draws shared parts from a file with measurements. One file, `watches/NNN/spec.yaml`, gives the front AND the side, top, bottom and turned views. Done: **ring, track, markers, hands, dial discs, case, lugs, crown, buttons, band**. Small dials, date windows, lettering and dial patterns go in `custom` for now; the back is drawn in `model.py`.

Examples: `watches/119` (steel, full spec), `watches/085` (the same watch in gold: only what differs), `tests/102full.yaml` (round case, separate lugs, leather), `tests/107full.yaml` (no lugs, angular ring, six-sided crown).

```
python3 watches/119/model.py           # front, back and sheet of a watch with a spec
python3 tools/builder/build.py watches/119/spec.yaml out.svg   # the front only
python3 tools/builder/test.py          # four watches against their checked drawings, limit 1 unit
python3 tools/builder/test_strict.py   # incomplete input must be refused
python3 tools/builder/specimen.py out.png
```

## Rules

- **No silent defaults.** A missing size stops the build and names the key. Write `none` if the watch really has no such thing.
- **Every part has `from`:** the photo or page its numbers were measured on.
- **Never force a shape into the nearest one.** Use `shape: points` with the watch's own half profile.
- Lengths are drawing units, or `"13.3mm"`. Angles are degrees from 12, clockwise.
- Colours are names from `colours`, `ink`, or a hex value.
- `like: 119` takes everything from another file; write only what differs. Only use it after checking on a photo that the parts really are the same.

## Parts

- **ring:** `layers` (from outside in: `r`, or `corners` with `bulge`), `edge` (smooth, or teeth), `scale` (groups of marks), `screws` (count, place, head, slot along, across or one angle each).
- **track:** `circles` and `marks`.
- **markers:** `each` for the ordinary hour, `except` for the others. `double` gives two bars, `none` leaves the hour empty.
- **hands:** `time` sets the angles, so hour and minute hand always agree. Shapes: baton, pencil, dauphine, sword, leaf, points. `extras` adds a lozenge or disc, `neck` a thin start, `strip` the glowing part.
- **mark shapes** (scale, track, markers): bar, dot, triangle, numeral, points. Numerals: sans, serif or roman; `facing` out, in, upright or readable.

- **case:** `kind: flanks` (sides run into the lugs), `lugs` (round case, separate lugs) or `ends` (no lugs). `sides` = half width at each distance from the centre, `top` and `below` = height at each distance, so the lugs bend down in the side view.
- **crowns:** one entry for the crown and for every button: `angle`, height `z`, `profile` from the case outwards; `round`, `six-sided` or `block`. `start` moves it off the line through the centre.
- **guards:** fixed pieces beside the crown, with their own outline.
- **band:** `links` (steps, rows, joints, rivets, studs), `leather`, `rubber`, `fabric`. `joins` says how it is fixed. The builder refuses a band that is wider than the space between the lugs, and a space between band and case that is not given as a measured `gap`. Leather has a grain and no sheen.
- **heights:** ring, dial and glass in the side views.
- **custom:** own SVG after a part, lying on the `dial`, the `ring` or the `slope` of the ring. For everything that makes a watch special and is not a part yet.

## Photo overlay

```
python3 tools/builder/overlay.py watches/004/front.svg photo.jpg --hands 63-68 --out over.jpg
python3 tools/builder/test_overlay.py
```

Works on every front drawing, also those not made by the builder. It finds the watch in the photo, turns the hands to the time shown, and then lists:

1. drawn edges that lie more than 1 unit from the nearest edge in the photo, with place, size and direction;
2. clear edges in the photo where nothing is drawn. This is how a missing facet or a case that ends too early shows up.

In the picture: green within 0.5 unit, yellow within 1, red more, grey no edge found, pink photo edge with nothing drawn.

- **It points, it does not decide.** Reflections, shadows and links that sit differently also show up. Look at the picture before you change a drawing, and confirm on a second photo.
- It needs a photo taken straight from the front, preferably with 3.5 pixels per unit or more (a case about 500 pixels wide).
- It refuses when it cannot find the watch, and when the photo is full of lines (an engraved dial). `WEAK FIT` means: far off, another watch, or placed wrongly.
- It does not judge colour, lettering, dial patterns or the sides and back.
- Do not put other people's photos in the repo.

## Known limits

Sans and serif figures use the font of the reader's device; height and width are fixed, details are not. Special figures need `points`.
