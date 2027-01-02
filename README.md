# Watch Atlas

A static website for recognising well-known watches from simplified drawings without logos.
Turn each watch, see its back and sides, tap its parts, narrow down by what you see, and quiz yourself.

## Folders

| Folder | What it holds |
| --- | --- |
| `watches/NNN/` | One watch: `watch.json` (all facts), `front.svg`, `back.svg`, `model.py` (3D model), `photo.jpg` (free licence only), and the generated `sheet.svg` and `turn.svg`. Five watches also have a generated `model.glb`, a 3D file |
| `watches/kit.py` | The drawing kit that turns a model into side, top, bottom and angled views |
| `groups/` | Lists and collections, one small file each |
| `vocab.json` | The fixed words for traits, features and collections |
| `site/` | Page, style and script sources, plus the anatomy drawings and `anatomy.json` (the part names and where they sit on each drawing) |
| `tools/` | `build.py`, `check.py`, `turn.py`, `model3d.py`, `hotspots.py`, `new_watch.py`, `publish_gate.py`, the drawing rules and the briefs |
| `docs/` | The built site. This folder goes live |

The number in `watches/NNN` is fixed for life and is not the rank. Ranks live in `groups/top-100.json`.

## Build

```
pip install -r requirements.txt
python tools/check.py          # quality gate, all watches
python tools/turn.py 29 30     # turn views for these watches (all: python tools/turn.py all)
python tools/model3d.py 1 4    # 3D files for these watches; look at every side before you commit one
python tools/build.py          # writes docs/
python -m http.server -d docs  # look at it on http://localhost:8000
```

Only the drawing tools need Python packages. The site itself is plain HTML, CSS and JavaScript.

## Publish on GitHub Pages

1. Create a public repository on GitHub and push this folder to its `main` branch.
2. In the repository, open **Settings**, then **Pages** in the sidebar.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.

After that, publishing a change is: build, commit, push to `main`. `.github/workflows/publish.yml` runs `tools/publish_gate.py` and puts `docs/` live only when it passes. If it fails, the site stays as it was.

To have the same test stop a faulty push on your own computer, run `git config core.hooksPath .githooks` once. Claude Code does this by itself.

To add a watch with Claude Code, open the repository and type `/add-watch Maker Model`. The steps it follows are in `.claude/skills/add-watch/SKILL.md`.

The custom domain is set by `site/CNAME`, which the build copies into `docs/`. To change the address, edit that file and the DNS record.

## Adding watches and groups

See `tools/ADD_WATCH.md`. Proposals wait in `backlog.md`.

## Rights

The drawings carry no logos and no maker names. Maker and model names in the text only say which watch is meant and belong to their owners. This project is not connected to any watch maker. Photos keep the licence and credit named in each `watch.json`.
