# Watch builder

Draws shared parts from a file with measurements. One file, `watches/NNN/spec.yaml`, gives the front, both sides, top, bottom, the turned views and the back.

Start a new watch with `python3 tools/builder/new_spec.py 126 <example>`, using the nearest one:

| Example | For |
|---|---|
| `119` | sides that run into the lugs, steel bracelet, turning ring |
| `102full` | round case, separate lugs, leather, Roman numerals |
| `104full` | chronograph: small dials, speed scale, buttons, stopwatch hand |
| `105full` | rectangle with side bars, rectangular track, fanned numerals |
| `107full` | no lugs, angular ring, six-sided crown, movement at the back |
| `125full` | cushion case, wire loops |
| `103win` `113win` `115win` `121win` | date under a magnifier, in a sloping frame, in two panes, turned |
| `109win` | digital screen |
| `142` | sharp-cornered case (`prism`), chain with leather (`chain`) |
| `136` | rubber strap with a metal plate (`sections`), slotted screws |
| `145` | bracelet of beads (`rows` with `links`), ring that sinks towards the glass |
| `options3` | rows, sections and screws on leather; italic text; Roman numerals without feet; own drawing on ring, band and case |
| `options` `options2` | guards, square buttons, rubber, fabric, moon, power reserve, day, second time zone, fade |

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
- **guards:** fixed pieces beside the crown, with their own outline. They lie under the case in the front view.
- **case, seen from 12 and 6:** `middle` must be nearly as wide as the case, or the builder refuses.
- **band:** `links` (steps, joints, rivets), `chain`, `leather`, `rubber`, `fabric`. On every kind but `chain`: `rows` (straight rows with `joints`, or separate rounded links with `links: [[from, to], …]` and `corner`), `sections` (another material from `d0` to `d1`, with `depth` for its side) and `studs` (with `slots`, one angle for each screw, in reading order). `inside: plain` for a bracelet without a pattern on the inside. `joins` says how it is fixed. The builder refuses a band that is wider than the space between the lugs, and a space between band and case that is not given as a measured `gap`. Leather has a grain and no sheen.
- **heights:** ring, dial and glass in the side views.
- **Outlines** (case, ring, dial, glass, plates): `r`, or `width, height, corner`, or `corners` with `bulge` (and `soft`), or `points` (with `curved`).
- **dial:** `layers`, with `fade` for another colour at the edge, and `patterns`: squares, stripes, waves, rings, rays. `leave_out` keeps small dials free.
- **screen:** digital screen: `layers`, `figures` (seven segments, `unlit` for the segments that are off), `words`, `signs`.
- **small_dials:** a list in drawing order, so a dial that lies over another comes later. Each says what it `shows`.
- **windows:** date, day, moon. Give the size you see. `turn` turns window and figures together.
- **magnifier:** the raised lens. The date below it is drawn as large as you see it.
- **lettering:** `text`, `around` (along a circle) and `bar`. Names of makers and of the model itself are refused: draw a bar.
- **order:** if the dial parts lie in another order than usual.
- **heights, extra for the turned views:** `floor`: the closed top of the case under the ring, when background shows between ring and band: `{r: 73, at: 24, fill: ..., wall: {half: 38, start: 60, end: 79, low: 9, fill: ...}}` (`half` is half the band width, `start` and `end` run from the centre towards 12 and 6, `low` is the height at the band; `wall: none` if not needed). `sunk`: a dial deep below the ring, so that it never covers the ring: `{r: opening of the ring, wall: colour of the inner wall}`.
- **back:** `items`: shape, teeth, notches, screws, text, around, bar, pattern, rotor, wheel, balance, jewels, line. Seen from the back.
- **custom:** `z` says what it lies on: `dial`, `ring`, `slope`, `band` or `case`. The same items, or own SVG, after any part, for what makes a watch special.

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

## Small things that cost time
- The page shows `turn.svg`, not `front.svg`. After every change run `python3 tools/turn.py NNN`; `check.py` refuses an old one.
- Look at the page in a browser too: `sheet.png` does not show stretched text.
- A text with a comma inside `{ }` needs quotes, also in `from`.
- `none` is fine for an empty list. `fill: none` draws only the outline.
- `heights.ring.face` is one height, or `[[distance, height], …]` for a ring that sinks or rises.
- `width` of a hour number or scale number is the width of two figures; `width` of a date or a line of text is the width of the whole text.
- `case.side_lines: [d, …]` gives upright edges on the case sides, `case.side_slots` dark openings in the crown side for buttons. Both for `flanks`.
- `kind: lugs`: give `lug_wall` when the lugs start as separate pieces on the case side; without it they run as one strip from tip to tip. `lug_inside: [[distance, half width], …]` when the space between them is not the same everywhere.
- `band.inside`: `plain`, or `{from, rows, studs}` when the links look different from behind.
- Scale numbers: `labels: [[angle, text, distance], …]` when they do not all stand at the same distance.
- Roman numerals: `serif: 0` for none, `stretch` for narrow or wide ones.
- `from watch import *` brings its own `H`, `body` and `S`. Use other names in `model.py`.
- Sheet over 200 KB: look for fine patterns first.

## Known limits

Sans and serif figures use the font of the reader's device; height and width are fixed, details are not. Special figures need `points`.
