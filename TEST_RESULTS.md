# Test results — Describe Your Cat in One Line

- Entrypoint: `main.py` (scaffold: templates/judged-text v1.0, adapted
  from its TypeScript entrypoint to Python per this bounty's kit;
  deviations: language only, output contract unchanged)
- Builder skill: skills/builder.md v1.0
- Technique used: techniques/one-liner.md O-2 rubric (gate at least 9/12)
  + O-3 generation/selection recipe, with the §23 pool rule (at least 40
  candidates, concrete-scene shapes, banned shapes excluded) and
  distinctiveness-first selection among passers. Winning shape: crime
  ritual / prey presentation — one exact habit chain (hair-tie theft,
  drowning in the water bowl, yowled delivery to the pillow) with looks
  (one-fanged tabby, kinked tail) fused into the same line.
- Candidate pool: 44 candidates in `CANDIDATES.md`, all scored on O-2,
  all at most 200 characters (longest 172). 43 of 44 pass the 9/12 gate.
  Winner is candidate #1 at 11/12, picked over the two 12/12 candidates
  for distinctiveness, per §19(b)/§23.
- Winning line (160 characters): "Miso is a one-fanged tabby with a
  kinked tail who drowns stolen hair ties in her water bowl, then yowls
  through the dark to deliver the wet corpse to my pillow."
- Runtime: Python 3.12.3 locally (kit grader runs Python 3.13;
  `main.py` uses only `os`/`sys` from the standard library, no
  version-specific features)
- Command: `python3 -P -s main.py <output-dir>` run twice into two
  separate output directories (grader-style isolated flags)
- Determinism: two runs byte-identical (`cmp` clean) — PASS
- Output: `entry.txt`, 161 bytes UTF-8 including one trailing newline;
  the line itself is 160 characters, 1 line — inside the gate of
  1–200 characters, one line, not only whitespace — PASS
- Default output directory is `/output`; an optional first argument
  overrides it for local testing. The program creates the output
  directory if needed and never deletes anything.
- Placeholder / absolute-path grep over repo files: no matches — PASS
- Grade-local: not provided by kit (server-graded program/v1; gate is
  the sealed entry.txt check above)
- Quality verdict: pending Reviewer tournament over the top 5 in
  `CANDIDATES.md` (#1, #2, #38, #35, #10)
- Analyst selection: pending

## Fix round — gate assertion in `main.py`

- Change: added a gate assertion in `main.py` before writing, verifying
  `ENTRY_TEXT` is 1–200 characters and single-line (no newline or
  carriage-return characters); it fails loudly instead of writing an
  entry the grader would reject. The winning line is unchanged.
- Re-test: `python3 -P -s main.py <output-dir>` run twice into two
  separate output directories — byte-identical (`cmp` clean) — PASS
- Output re-verified: `entry.txt` is 161 bytes (160-character line plus
  one trailing newline), 1 line, exact winning line — PASS
