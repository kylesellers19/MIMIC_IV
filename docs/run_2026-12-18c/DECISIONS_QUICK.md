# Open decisions: quick sheet (2026-12-18)

Every choice in `docs/run_2026-12-18b/DECISIONS.yaml` is still empty. The sheet lists them with what blocks the chart review first, and gives no recommendation. Option order means nothing. The full memos are linked from the YAML.

**Terms used below:**
- **Chart review** (also called adjudication): clinicians read 400 sampled hospital charts and record whether fatty liver is documented.
- **Code set:** the diagnosis codes that count as "coded" MASLD.
- **Amendment:** a dated addition to the analysis plan, committed before the analysis it governs.
- **GOLD_HOLDOUT:** admissions set aside and never used to build a model.
- **Silver label:** the keyword rule's answer, which is known to be imperfect.

## A. These block the chart review

1. **N-08 · What do reviewers get in return** (authorship, time, data access, credit)? *Kyle alone.*
   - Write the offer → the one-page invitation can go out. Until then, no clinician can be approached.
2. **Criteria sign-off (D1–D8, C2).** Do the clinician reviewers accept the chart-review rules? *Clinician.*
   - Signed off → the rules are frozen and practice charts can start.
   - Not yet → no chart can be reviewed.
3. **N-06 · Are the chart rules written independently of the language-model prompt, or matched to it?** *Kyle, after the clinician.*
   - Independent → the comparison with the model is against a separate standard.
   - Matched → agreement on the matched points is partly built in, and the paper must list them.
4. **P6-06 · Does "possible" fatty liver count as positive, or only "definite" and "probable"?** *Clinician.*
   - Definite or probable → as drafted; "possible" becomes a side analysis.
   - Also possible → a different main rule.
5. **P6-04 · Alcohol question: grams per week, or none / social / heavy?** *Clinician.*
   - Grams → as drafted; most charts will say "not documented".
   - Plain scale → the forms are remade before practice, and the alcohol subgroup analysis is lost.
6. **P6-02 · When two reviewers disagree, who decides?** *Kyle, after the clinician.*
   - A third reviewer → needs a third credentialed clinician.
   - Discussion between the two → no extra person.
   - Leave unresolved → those charts drop out, and the weights no longer add up to the population.
7. **P6-05 · Cell D (no code, no keyword) may show almost no positives in 100 charts. What then?** *Kyle alone.*
   - Accept, and state now how a result of 0 or 1 is reported → a wording change only.
   - Draw more D charts → changes the sample and the weights; must happen before any review.
   - Move charts to D from another cell → same as drawing more.
8. **N-03 · Admissions where the language model saw no relevant sentence: report them apart, or as the model's errors?** *Kyle alone.*
   - Apart → two sensitivity figures.
   - As errors → one figure for the whole pipeline.

   Must be fixed before any chart result is seen.
9. **Registration (also D-04 and N-07) · Register the plan publicly, rely on the git history, or register only what has not been run?** *Kyle alone.*
   - Register now → the paper can cite a registry entry, and must say it came after the first results.
   - Git history only → nothing waits; the paper describes what GitHub's record shows.
   - Register the unrun part → the chart review waits for the filing, which waits for sign-off and D-01.

   Packets are ready: `docs/run_2026-12-18b/registration_packets/`.

## B. Everything else

10. **D-01 · Is code 571.9 in the main code set?** *Kyle alone.*
    - Keep → the drop values become a side analysis.
    - Drop → a plan amendment, and the main numbers change slightly.
    - Decide later → neither set can be called "chosen in advance".
11. **Rule tags · Publish the two tags that mark the frozen keyword rule, or reword four sentences?**
    - Publish → run `scripts/push_rule_tags.sh --yes`.
    - Reword → four one-line edits.
12. **Re-tag the rule file as v1.1.1** after a two-line import-path change?
    - Yes → a new tag name for any registration to cite.
    - No → one methods line says why.
13. **The 27 November history rewrite** (comments and test text only): mention it in full, briefly, or not at all?
14. **D-05 · Correct the old "pre-registered" sentence in the draft kept outside the repository?**
    - Correct → D-05 closes once registration is settled.
    - Leave → it stays partly open.
15. **Timing sentences unsupported under any registration choice** (methods :116 and 12 others): reword them, or leave them?
16. **D-02 · Transformer model: keep the chunked BERT, rerun with the long-document model, or drop the transformer?**
17. **D-03 · Code licence:** permissive (MIT / Apache), copyleft (GPL), or none? The repository is already public with no licence.
18. **D-06 · How strongly to state that the transformer lost to word counts:** at face value; narrowly (as drafted); after rerunning the encoding (supersedes the locked hashes); or drop the claim?
19. **D-07 · How the notes model is trained for the paper:**
    - with keyword sentences removed;
    - with keywords masked (the run's own numbers count against this);
    - by cross-validation on the 400 reviewed charts (waits for review);
    - or the first and third together.
20. **P6-01 · Charts marked "can't tell": left out, or counted as negative,** for the headline number? Both are computed.
21. **P6-03 · Agreement statistic:** linear or quadratic weighting? Both are computed.
22. **N-02 · Language-model labels made with two prompt versions:**
    - re-ask about 84,000 units (22–46 hours);
    - keep them and report the bounds;
    - and/or never use them as a model input.
23. **N-04 · Main note measure: the keyword rule (as sampled), the language model, or both?**
24. **N-05 · An alternative sentence-section rule:** drop it, or run it as a side analysis on development data?
25. **N-09 · Lines the push gate flags in two held-back files:**
    - have someone entitled to read notes check them;
    - relax the gate by a stated rule;
    - keep the files local;
    - or reword them.
26. **Amendment (r) 2 · Long-document fine-tune (S25):**
    - not now;
    - on a cloud GPU (needs a data-use plan);
    - on this Mac with fewer fits (about 10.5 days).
27. **Amendment (r) 3 · Class imbalance:** unweighted; weight the positives; or halve the negatives (about 45% faster).
28. **Amendment (r) 4 · Hypothesis:** state none, or write one before the run.
29. **Amendment (r) 5 · The five departures from the original prompt:** accept all, or change some (costs per row in the sheet).
30. **Amendment (s) · Remove the four phenotype codes from the diagnosis-count feature and refit:**
    - sign as drafted → the refit may run;
    - sign with changes;
    - or not adopt → the leak is stated, not fixed.
31. **Amendment (t) · The list of reported model metrics:**
    - sign as drafted (188 of 308 were already computed, and it says so);
    - sign with changes;
    - or not adopt → Table 4 is labelled "not pre-specified".
32. **Small counts already public in 28 files:**
    - leave them;
    - commit corrected copies (history keeps the old ones);
    - rewrite history;
    - make the repository private;
    - ask PhysioNet;
    - or only prevent new ones.
33. **References:** supply titles and journals so entries can be verified under the stricter rule; confirm the R24 and R27 candidate DOIs; or drop the uncertain ones.
34. **Commit this work:** which of the three runs' files to commit, or none.
