# Watch Atlas

Public site of iconic watches at watches.nomes.dev: no ads, no sales. A push to `main` puts `docs/` live.

## Read before you start

- Adding, drawing or correcting a watch: the `add-watch` skill, then `tools/ADD_WATCH.md` and `tools/RULES.md` in full.
- Drawing with the builder, or laying a drawing over a photo: `tools/builder/README.md`.
- Folders and build commands: `README.md`.

## Always

- **Simplified, never wrong.** Every shape kept matches photos of the exact version drawn, in the front, side, turned and back views.
- **No logos or trademarked names** in a drawing, and no awkward gap where one was.
- **The maker is never the checker.** Someone who did not make a drawing or text compares it with photos and sources before `review` says it is checked.
- **Photos:** only with a clear free licence, with credit. **Prices:** in euros.
- **Descriptions** are detailed enough for someone who cannot see the drawing.
- **Work notes and agent rules stay off the site.** Edit `site/`, `watches/`, `brands/` and `groups/`; `docs/` is made by `tools/build.py`.

## Working

- `git pull` and read the log first: several chats push to `main`.
- Draw in batches of five, report the tokens used, and pause when the owner's usage limit may run out.
- Checked work goes to `main` without asking the owner. Unfinished work goes on a branch.

## Publishing

`tools/publish_gate.py` tests the commit and blocks the push to `main` when it fails. When it blocks, fix the cause; the gate is never skipped (`--no-verify`) or loosened to get work through. If `git config core.hooksPath` does not print `.githooks`, run `git config core.hooksPath .githooks`.
