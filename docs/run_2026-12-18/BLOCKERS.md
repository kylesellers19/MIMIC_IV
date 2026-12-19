# Blockers — run_2026-12-18

Each entry: what failed · what was tried (at most three attempts or 20 minutes) · what was skipped as a result. Findings about material that predates this run are headed `FINDING`.

## F-01 · FINDING — the September 571.9 page gives back the count it suppresses

- **What was found.** `docs/sensitivity_5719.md` writes the number of sampled charts that would change cell as a range from 1 to 10. Its "revised allocation and weights" table then prints the revised per-cell sample sizes next to the current ones. Subtracting one column from the other gives the exact count. The revised weights in the same table, divided into the public cell totals, give it as well. `docs/run_2026-09-19/results/sens_5719.json` holds the same revised allocation and weights.
- **How it got through.** The 11 November audit set design allocations aside as not being counts. These are allocations, but their difference is a count of charts below 11.
- **What was done.** Nothing was changed. The prompt says the original page stays, and both files have been public since September. The v2 page and the memo written by this run do not repeat the revised allocation or the revised weights; they give ranges that follow from public numbers.
- **What is waiting.** Whether the two tracked files are corrected, and whether that is worth doing given that the values remain in the public history. That is Kyle's call.

## B-01 · PhysioNet credentialing lead time could not be given in days

- **What failed.** Phase 7.3 asks for the credentialing lead time from the documentation. The public pages state the requirements and no processing time.
- **What was tried.** Four public pages were opened read-only: the two project pages (MIMIC-IV v3.1, MIMIC-IV-Note v2.2), the CITI course instructions and the general "about" page. A fifth address for a credentialing page returned "not found". The application page is behind a sign-in and was not opened.
- **What was skipped.** A number of days. The summary gives the steps that take time and what a reviewer must hold, and says that the duration and whether a reference is required are not established.

## F-02 · FINDING — per-cell percentages of the sample imply counts below 11

- **What was found.** `docs/run_2026-09-19/results/packet_feasibility.json` and `docs/adjudication/packet_specification.md` give availability percentages for the sampled charts by cell and for the 20 practice charts. The denominators are public (80, 150, 70, 100 and 20). Of 128 by-cell percentage fields in the results file, 33 correspond to a count, or a complement, of 1 to 10 charts. Of 32 fields for the practice set, 30 do. The values were counted by a script and not printed.
- **How it got through.** The small-count checks look at counts, not at percentages over a known small denominator.
- **What was done.** Nothing was changed. Both files have been public since September. The Aim 1a draft written by this run uses the all-sample percentages only, where every count and complement is 11 or more.
- **What is waiting.** Whether a percentage of sampled charts falls under the small-count rule, and if so whether these two files are corrected. Kyle's call.
