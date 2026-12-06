# BUILD_LOG — One Line, One Excuse

Bounty: `u-gendhis-one-line-one-excuse-cf344000`
("One Line, One Excuse", $2, free entry,
opens 6 Dec 2026 10:21 WIB, closes 7 Dec 2026 10:20 WIB)

Built fresh after the bounty opened (post-opening build, 6 Dec 2026
10:34 WIB run). BUILD ONLY: no kit downloaded, no bundle, no submit —
those steps run top-level later and need the user's explicit green light
for kit execution risk. No old entry files were read or reused as source.

## What was built

A Python 3 entry (`main.py`) that writes exactly one excuse line to
`/output/entry.txt`: the excuse a game studio gives for delaying its
biggest game yet again.

The line (132 characters, one sentence):

> We delayed the game again because the day-one patch is now bigger than the game, and we refuse to ship a patch with a game attached.

## Why this line

- On-subject: it is exactly an excuse for delaying the studio's biggest
  game again, spoken as the studio itself.
- Comic surprise: the turn is the inversion — the patch, meant to fix the
  game, has outgrown it, so the product hierarchy flips and the game
  becomes the attachment. The reader expects a technical delay reason;
  instead the delay is a matter of pride about which thing is bigger.
- Believable: day-one patches ballooning past the game they patch is a
  real, familiar modern-gaming complaint, so the excuse reads as something
  a studio could almost actually say.
- Lands in a single breath: one sentence, no setup, no list, no second
  thought — the whole joke is inside the line.
- Distinct from the field: the 50 submissions visible at build time lean
  heavily on unionised NPCs, a striking/sick final boss, and an open
  world too big to cross. None of them uses the day-one-patch angle, so
  this line is not a duplicate or near-duplicate of any existing entry.
- Length: 132 characters, well under the 200-character gate.

## Verification

- `python3 main.py` run locally: `/output/entry.txt` contains exactly the
  line above plus a trailing newline, mode 0644.
- Gate check: 132 characters, UTF-8, one line, one sentence, not only
  whitespace.
- Deterministic: the line is a constant; no network, no input files,
  no randomness. Two runs produce byte-identical output.
- Kit checks: NOT run in this build-only run (no kit downloaded, per
  task instructions); they run top-level later.
- Repo: https://github.com/Mitselwixel/one-line-one-excuse
  (public, created 2026-12-06T03:35:37Z, after the 03:21:23Z opening).
- Commit: 502af3a4fcfb2bbee2eccbb83557b62c497eb1b9, verified live
  (authenticated `gh api`, commit page matches). About set: description,
  homepage https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000,
  topics bounty, make-fun, makefun.

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `README.md` — make.fun readme template with the three badges filled in.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry's account.
