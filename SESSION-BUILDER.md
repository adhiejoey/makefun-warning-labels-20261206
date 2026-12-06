# Builder session — Machine-Written Warning Labels, One Line Each

- Bounty: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`
- Title: Machine-Written Warning Labels, One Line Each
- Prize: $2 · Deadline: 6 Dec 2026 21:00 WIB (2026-12-06T14:00:00Z)
- Local repo: `~/workspace/make-fun/batch-1206-morning/makefun-warning-labels-20261206`
- GitHub repo (coordinator creates): `adhiejoey/makefun-warning-labels-20261206`
- Scope: build only — NO push, NO submit, NO repo creation (coordinator's job).

## Steps taken

1. Downloaded the kit from
   `https://make.fun/c/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/kit`
   → `kit.tar.gz` (8,743,110 bytes), extracted to `kit/`.
2. Read `kit/.../RULES.txt` in full. Gate: `/output/entry.txt` must be UTF-8
   text of 1–200 characters, not only white space. Judge: pairwise, wit
   first, then originality, then punchline strength; one sentence, label for
   humans, AI voice; punchline on the last few words.
3. Wrote v1 of `entry.txt` (122 chars), `main.py` (stdlib-only copier +
   fail-fast gate guard), `README.md` (three live make.fun badges),
   `STRATEGY.md`, `LICENSE` (MIT), `.gitignore`.
4. `git init`, commit 1 = initial build.
5. Real revision of `entry.txt`: tightened the punchline from "everything
   they never read" to "the parts he never read" (122 → 119 chars), commit 2.
6. Rehearsal from a fresh copy: `python3 -P -s main.py` with an empty
   `MAKEFUN_OUTPUT_DIR`, CWD repo root → exit 0, output byte-identical to
   `entry.txt`.
7. Curl-checked all three badge URLs → HTTP 200 each.

## Final entry (exact text, 119 characters)

```
WARNING: This human pastes 40 pages at 2 a.m., asks for a one-line summary, then blames me for the parts he never read.
```

## Handoff to coordinator

- Repo is local-only, 2 commits, check-ready. Do NOT rebuild the entry;
  push as-is to `adhiejoey/makefun-warning-labels-20261206`, set About +
  topic, run the kit check, then submit.
- HEAD sha and rehearsal/badge results are in the builder's final report.
