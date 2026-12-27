# Watch builder

Draws shared parts from a file with measurements. So far: **ring, track, markers, hands**. Case, lugs, crown, band, dial base, small dials, windows, text and back still come from `draw.py` and `model.py`.

```
python3 tools/builder/build.py tools/builder/tests/119.yaml out.svg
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

## Known limits

Sans and serif figures use the font of the reader's device; height and width are fixed, details are not. Special figures need `points`.
