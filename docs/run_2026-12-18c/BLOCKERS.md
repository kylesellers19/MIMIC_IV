# Blockers and findings (run_2026-12-18c)

Every phase completed. Phase 5 had nothing to apply, because every choice is empty; that is a state, not a failure.

## B-01 · One verifier output stays uncommitted

**What failed.** The push gate's check d3 flags `docs/run_2026-12-18c/results/citations/unresolved.md:253`. The line is a candidate record listed under R26: a paper title as PubMed returned it, which overlaps an extractor sentence window.

**Tried** (one attempt). The cause is a published title, which cannot be reworded without misquoting the record. Under guardrail 5 the file stays untracked.

**What is committed instead.** The same run's `citations.json` and `verified_references.md` passed the gate and are committed. The candidate list is available locally.

**Skipped.** Nothing else.

## F-01 · Under the strict rule, most registry entries cannot be verified

The tightened rule needs the registry to *state* a title and a journal. Only R02–R05 do, so 4 of 28 entries verify, against 20 of 23 in November.

**Draft lines affected.** 25 lines in the methods draft, the results skeleton and the (q) methods draft cite entries that are no longer verified (`phase4_citations.md`). Methods `:381`, the reference-notes paragraph, accounts for many of them. No citation was edited.

**What would fix it.** A person adds each title and journal from the paper itself. Copying them from the API response the check uses would make the check agree with itself.

**Not done.** The tracked outputs (`docs/references/verified_references.md`, `unresolved.md` and the November `citations.json`, which the methods' reference-status block reads) were not regenerated, so they still describe the old rule. Regenerating them is listed for Kyle.

## F-02 · R24 and R27 stay candidates

**What was found.** Both DOIs resolve in PubMed and Crossref, and the publisher records agree with the briefs on author and date.

**Why they stay candidates.** Neither brief states a title, so there is no claimed title for the record to confirm. Both stay `candidate_doi`.

**Not checked.** "240 charts reviewed" and "Mayo Clinic" (the metadata hold neither).

## F-03 · The gated push script pushes a different local branch

`scripts/run1110_gated_push.sh` runs `git push origin run/2026-09-19`, which pushes the local branch of that name. The nine commits are on `spark-pipeline`, and local `run/2026-09-19` is still at `b12c57d` (an ancestor, so it can be fast-forwarded). Run as things stand, the script would push nothing new. The final report gives the commands. Nothing was pushed.

## F-04 · The registration packets name the remote head

The packets state the public head as `b12c57d`, which is true while nothing is pushed. After a push they need regenerating with `docs/run_2026-12-18b/scripts/phase6_packets.py`.

## Carried from run (b): now resolved

| (b) item | how it was resolved here |
| --- | --- |
| B-02 (dry gate without the locked artifacts) | (g) now hashes them against their lock records |
| F-02 (gate failures on run (a) files) | fixed at the cause; the gate passes on the full range |
| F-03 (scripts undoing fixes) | the scripts are patched and tested |
| F-04 (Chung 2013 missing from the registry) | added as R28; unresolved under the strict rule |
| F-05 (packets fixed to today's text) | regenerated; identical, since their targets did not change |
| B-01 and F-01 (R24 and R27) | see F-02 above |
