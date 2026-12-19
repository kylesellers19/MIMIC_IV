# Phase 7 — reviewer machinery, without the reviewer (run_2026-12-18)

Counts only. No packet text was printed or kept. No preferred answer is given on any open item.

## 1. Packet generator dry run

`scripts/make_reviewer_packets.py --dryrun`, run on 2026-12-18. Result: `docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json`.

| | 19 September | 18 December |
| --- | --: | --: |
| Charts (400 sample + 20 training) | 420 | 420 |
| Packets written | 420 | 420 |
| Exceptions | 0 | 0 |
| Packets whose discharge text length equals the notes index | 420 | 420 |
| Charts with a discharge summary | 375 | 375 |
| Radiology reports | 2,777 | 2,777 |
| Laboratory rows | 9,303 | 9,303 |
| Vitals and anthropometric rows | 8,352 | 8,352 |
| Medication order rows | 18,920 | 18,920 |
| Leak checks in structured text: ICD-shaped tokens after values and day offsets are removed, code long titles, demographic labels, 8-digit numbers, cell labels, markup, the chart's own identifiers | all 0 | all 0 |

- **Complete: yes.** Every one of the 58 fields other than timings is identical to September's record.
- **Against the criteria.** The operative criteria are still Draft 1 (`docs/adjudication_criteria.md`, last changed 2026-08-19, not signed off). Its §1 lists six things a reviewer sees and four exclusions. The packet has a section for each of the six and the leak checks cover each exclusion.
- **Against the revision proposal.** `docs/adjudication/criteria_revision_proposal.md` is a proposal, not in force. Its Part 3 lists changes to the reviewer forms and none to the packet contents.
- **Against the extractor.** The generator does not use the language-model sentence extractor (`scripts/liver_sentences.py`). It reads the raw tables and uses the September notes index only to check text length. Nothing it depends on has changed: the generator, the packet specification and the form template are all at their 19 September commit (`eeed2a9`).
- **No version stamp.** A packet does not record which criteria version or which generator commit produced it. Whether one is wanted before final generation is not decided anywhere.
- **Housekeeping.** The dry run overwrites September's results file. That file was copied aside first and put back afterwards; `git status` shows it unchanged. The temporary packet folder under `data/` was removed by the script, as designed.

## 2. N-08 — what the "What reviewers are offered" section has to contain

The section in `docs/adjudication/reviewer_onepager.md` reads "To be completed by the study lead." The page is marked not ready to send until it is filled. Fields, empty:

**Authorship**
- Offered or not: [to fill]
- On which paper or papers: [to fill]
- Conditions (what a reviewer must do to qualify): [to fill]
- Position or order, if stated in advance: [to fill]
- What happens if a reviewer stops part-way: [to fill]

**Time commitment**
- Hours asked of each reviewer (the page currently estimates these; confirm or replace): [to fill]
- Calendar window, start and end: [to fill]
- Practice set and calibration meeting, when: [to fill]
- Consensus or third-reader time for disagreements, if any: [to fill]

**Data access**
- Who arranges and pays for credentialing and training: [to fill]
- How packets reach the reviewer and where they may be kept: [to fill]
- What the reviewer must do with packets and forms afterwards: [to fill]
- Who the reviewer contacts about access problems: [to fill]

**Acknowledgement**
- How a reviewer who is not an author is acknowledged: [to fill]
- Whether a reviewer may decline to be named: [to fill]

**Anything offered that is none of the four** (left for you to add or strike): [to fill]

## 3. PhysioNet credentialing — lead time and what a reviewer must hold

Source: PhysioNet's public pages for MIMIC-IV v3.1, MIMIC-IV-Note v2.2 and its CITI course instructions, opened on 2026-12-18 through an automated page reader. The credentialing application itself is behind a sign-in and was not opened. Confirm the details on the pages before quoting them to anyone.

**What a reviewer must hold before seeing a single packet**

1. A PhysioNet account in their own name with **credentialed-user** status.
2. The **required training accepted by PhysioNet**: CITI "Data or Specimens Only Research". The CITI instructions page also requires the "Conflicts of Interest" module, and asks for the full training report, not the certificate.
3. The **PhysioNet Credentialed Health Data Use Agreement 1.5.0 signed for each project** the packets draw on. A packet holds note text (MIMIC-IV-Note v2.2) and laboratory, vitals and medication rows (MIMIC-IV v3.1), so that is two signatures. Both project pages say only credentialed users who sign the agreement can access the files.
4. The study's own condition (`docs/adjudication/reviewer_brief.md:50`): access is personal and cannot be shared, and no packet, excerpt or screenshot may be passed on or sent to an online service.

**Lead time**

- **No processing time is stated** on any of the pages opened. This summary therefore cannot give a number of days.
- The steps that take time, in order:
  1. CITI account, affiliation and the two modules. Self-paced; the page states no duration.
  2. The credentialing application and PhysioNet's review of it. No time stated on the public pages.
  3. Uploading the training report and its acceptance.
  4. Signing the agreement on each of the two project pages. This is a form on the page.
- Steps 1 and 2 can be started the day a reviewer agrees. Nothing in the study has to be ready first.
- The study has no reviewer in this process yet. No reviewer has been recruited.

**Not established here.** Whether the application asks for a reference or supervisor and how long PhysioNet takes to act. Both are on the signed-in pages.

## 4. Adjudication criteria — what waits on a clinician and what waits on you

Sources: the collated table in `docs/adjudication_criteria.md:118-127` (D1–D8), N-06 in `docs/run_2026-11-10/DECISIONS_FOR_KYLE.md:122`, `docs/run_2026-09-19/phase6_decisions.md` (P6-01 to P6-06), and the "Sign-off" line of each item in `docs/adjudication/criteria_revision_proposal.md`. The split of the proposal's items is the proposal's own labelling, repeated here, not a new judgement.

### Waiting on a clinician

| item | what has to be settled | where |
| --- | --- | --- |
| Sign-off of the criteria as a whole | Draft 1 "requires clinician review and sign-off before use" | `adjudication_criteria.md:3` |
| D1 | The response scale, and whether positive means Definite + Probable | criteria §2; also proposal C3 and P6-06 |
| D2 | Ultrasound echogenicity: Probable, or Definite when the radiologist states steatosis | criteria §3c |
| D3 | Hedged imaging: Possible or Probable | criteria §3e; proposal C1 (which words count as hedging) |
| D4 | Whether evidence during and before the admission both count | criteria §4 |
| D5 | Whether newer negative imaging overrides an older positive | criteria §5 |
| D6 | Alcohol: gram-per-week bands or a qualitative scale | criteria §6b; P6-04 follows from it |
| D7 | Time per chart | criteria §7. Settled by reviewers doing the 20 practice charts |
| D8 | Disagreements: third adjudicator or consensus discussion | criteria §8. The proposal calls it clinical because it commits a third reader's time |
| C2 | Trace or minimal steatosis on biopsy | proposal Part 2 |
| Confirmations the proposal flags as clinical | The incidental-mention list (A2), the hedging word list (A3), the unqualified echogenic liver (A4), the ordering rules and modality hierarchy for conflicting evidence (A6), the "available to be coded" framing for historical evidence (A8), requiring an explicit causal statement for other causes (A11) | proposal Part 1 |
| N-06, clinician part | Clinician review of the language-model admission rule, outstanding under either option | `DECISIONS_FOR_KYLE.md:156` |

### Waiting on you

| item | what has to be settled | where |
| --- | --- | --- |
| N-06, the option | Chart criteria written independently of the prompt, or aligned to it | `DECISIONS_FOR_KYLE.md:122-160` |
| Whether the revision proposal is taken up at all | It is untracked and not in force. It also fails the push gate as written (N-09) | proposal `:3`; `BLOCKERS.md` B-01 of the November run |
| Items the proposal labels measurement decisions | No liver-inclusive imaging (A1), uninterpreted quantitative values (A5), how far back "before" reaches (A7), Not applicable against Insufficient (A9), kappa over five or four levels (A12), the data dictionary's level-combining rule (A13). Also the measurement halves of A2, A3, A6 and A10 | proposal Part 1 |
| P6-01 | "Insufficient information" excluded or counted negative in the headline | `phase6_decisions.md:5` |
| P6-02 | Final label rule for double-reviewed charts that disagree (the analysis side of D8) | `phase6_decisions.md:17` |
| P6-03 | Weighting for the ordinal kappa | `phase6_decisions.md:30` |
| P6-05 | Precision in cell D at low prevalence (a design finding to accept or act on) | `phase6_decisions.md:54` |
| N-08 | What reviewers are offered (section 2 above) | one-pager |
| D-01 | Keep or drop 571.9. After Phase 1 of this run the weights no longer force it to precede review | `D-01_decision_memo.md` |
| Your own timed pilot | The 30-chart study-team set drawn on 10 November, to replace the estimated minutes | one-pager "Time" |
| Regenerating the forms | One command, after sign-off | proposal Part 3 |

### Waiting on a person who does not exist yet

- Two reviewers, each credentialed as in section 3. None is recruited.
- A third reader, if D8 goes that way.
- The 20 practice charts and the one permitted revision of the criteria after them (criteria §9).

### Order these impose

Nothing in the first table can start before a clinician is engaged. Nothing in the second table needs one. The one-pager cannot be sent until N-08 is filled, so N-08 is what stands between the second table and the first.
