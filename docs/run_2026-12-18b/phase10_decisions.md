# Phase 10: the decision file and the staging script (run_2026-12-18b)

## `DECISIONS.yaml`

`docs/run_2026-12-18b/DECISIONS.yaml` is written by `scripts/phase10_decisions.py`. It holds 36 decisions, and every `choice:` is empty.

**Order.** The nine entries with `blocks_adjudication: true` come first:
- N-08
- the criteria sign-off (D1–D8, C2)
- N-06
- P6-06
- P6-04
- P6-02
- P6-05
- N-03
- `registration` (it blocks adjudication under option C only)

D-01 comes next. It no longer blocks adjudication; it is placed here because it is the decision the other memos refer to most.

**What each entry holds:**
- the question;
- the option keys, each with what it means and what it changes or blocks;
- what the decision blocks;
- the memo path;
- `decided_by` (`kyle`, `clinician` or `kyle_with_clinician`);
- what `apply_decisions.py` stages for it;
- an empty `choice:`.

No option is preferred, and option order means nothing.

**Coverage.**
- **Earlier decisions:** D-01 to D-07, P6-01 to P6-06, and N-02 to N-09 (D-04 and N-07 point to `registration`).
- **Amendments:** (r) decisions 2–5; (s) and (t), each with its sub-decisions left in its draft.
- **This run's items:**
  - `registration` (A, B, C);
  - `rule_tag_push`;
  - `suppression_cleanup` (P-1 to P-6);
  - the v1.1.1 re-tag;
  - disclosure of the 27 November rewrite;
  - what remains of D-05;
  - the unsupported timing sentences;
  - R24–R27;
  - whether this run's changes are committed.

**Reading the blocking chain.**
- N-08 is the only adjudication blocker that is Kyle's alone and does not wait on someone else.
- The clinician's sign-off waits on N-08.
- N-06, P6-02 and P6-05 are Kyle's, but they shape what the clinician is shown or must happen before any chart is reviewed.
- This states what the memos record; it is not advice on what to choose.

## `scripts/apply_decisions.py`

**What it does.** It reads a filled copy of `DECISIONS.yaml` and writes into a staging folder only. Every write is checked to lie inside that folder.

**What it never does:**
- edit a repository file;
- run git;
- push;
- run an analysis.

**Guards:**
- It refuses the canonical `DECISIONS.yaml` unless `--allow-real` is given.
- It refuses a staging folder inside the repository other than under `docs/run_2026-12-18b/`.
- It refuses an option key that is not in the entry.
- Each manuscript edit is checked against the SHA-256 its packet records. If a target file has changed since, the edit is reported as a conflict in `SUMMARY.json` and that file is not staged.

| decision | staged |
| --- | --- |
| `registration` | the chosen packet's edits applied to copies of the methods draft, reference standard, README and checklist; the packet's REGISTRATION.md, ATTACHMENTS.md and MANUSCRIPT_EDITS.md |
| `rule_tag_push` | `do_not_push`: the four "not in the public repository" edits on the same copies. `push`: a text file naming `scripts/push_rule_tags.sh` (not run) |
| `D-01` | the Aim 1a draft with each `⟦D-01 · keep … · drop …⟧` replaced by the chosen value |
| `amendment_s`, `amendment_t` | the draft's proposed text, headed for appending to the plan. The plan itself is not touched |
| `amendment_r_2`–`_5` | the (r) draft's proposed text with the four choices listed on top, once all four are filled |
| `suppression_cleanup` | `P-2_replace_files`: the 28 corrected copies with a manifest of target paths |
| anything else | a dated line in `DECISION_RECORD.md` |

### Validation

Every case ran on copies with invented choices, staged into the scratchpad:

| case | result |
| --- | --- |
| A + do not push + keep + (s) + (t) + all of (r) + P-2 | 16 of 16 edits; 0 of 31 D-01 markers left; 3 amendment files; 28 copies |
| B + push + drop + one (r) decision | 4 of 4 edits; push command file; (r) recorded only |
| C only | 12 of 12 edits |
| do not push only | 4 of 4 edits |
| unknown option key | error, exit 1 |
| nothing filled | record only, exit 0 |
| canonical file | refused |
| staging inside `docs/` | refused |
| target file changed (throwaway copy of the tree) | conflict reported, that file not staged, exit 1 |

`git status` and the SHA-256 of `DECISIONS.yaml` were the same before and after.

### Known limits

- **Two staged versions of the methods draft.** The corrected copies were made from the committed text (`git show HEAD:`). Under P-2, the staged suppression copy of `docs/manuscript_methods_draft.md` therefore lacks this run's working-tree edits, and differs from the registration-staged copy. Merging the two is left to whoever applies them.
- **Packet hashes go stale.** The packet SHA-256 values are of today's working tree. Any later edit to those four files makes the packets report conflicts until they are regenerated with `scripts/phase6_packets.py`.
