# Amendment (r) — decision sheet for decisions 2–5 (run_2026-12-18, Phase 3)

Source: `docs/run_2026-11-29/AMENDMENT_r_DRAFT.md` (unsigned, untracked). No computation was done for this sheet, S24 was not implemented and no fine-tuning was started. No preferred answer is given. Decision 1 (GOLD_HOLDOUT not scored) was taken on 2026-12-02 and is not reopened here.

**Pilot numbers this sheet uses.** The pilot of 28–29 November wrote no file in the repository. The recorded numbers are those in the draft's "Compute" section and in the session note saved on 2026-11-29: Clinical-Longformer about 31 hours per training epoch on the DEV subsample, 0.34 examples per second training and 1.47 predicting (4,096 tokens, batch 2, fp32, MPS); Bio_ClinicalBERT about 4.8 hours per epoch, 10.9 and 37.6 examples per second (512 tokens, batch 8, fp32, MPS). Everything below is arithmetic on those figures. TEST prediction time is scaled by admissions (6,164 against 23,816), because TEST piece counts were not recorded.

## Decision 2 — Clinical-Longformer (S25)

Refreshed wall-clock, this Mac, GPU to itself. One fit trains on 72% of the DEV subsample: 22.3 hours per epoch. The draft's figures counted training only. The design also evaluates on the validation set twice per epoch (about 1.2 hours per epoch), predicts each held-out fold (about 1.4 hours per fold) and predicts TEST with all five fold models (about 1.9 hours per model). Early stopping can end a fit after 1.5 epochs at the earliest and 4 at the latest.

| | training | validation, out-of-fold and TEST prediction | total |
| --- | --: | --: | --: |
| As drafted: 7 fits, stopping at 2 epochs | 312 h | 33 h | 345 h, about 14 days |
| As drafted: 7 fits, running to 4 epochs | 625 h | 49 h | 674 h, about 28 days |
| Option (iii): 5 fits, at most 2 epochs | 223 h | 28 h | 251 h, about 10.5 days (draft: about 9) |
| Option (ii): cloud GPU | not estimable | not estimable | the pilot recorded no GPU throughput |

For comparison, Bio_ClinicalBERT (S24) as drafted: 55 hours at 2 epochs, 106 hours at 4 (draft: about 2 and 4 days). The draft's "predicting TEST takes under an hour" is per fold model; with five it is about 2 hours.

| option | leaves open in D-02 | leaves open in D-06 | what the methods would have to say about the transformer arm |
| --- | --- | --- | --- |
| (i) Do not run it now | All of it. The long-document model the methods plan named is still not run. | Whether a long-context model would do better. S24, if run, speaks only to "frozen versus fine-tuned". The frozen arm's 85% coverage is untouched. | The arm is chunked Bio_ClinicalBERT in 512-token pieces, frozen (of record) and fine-tuned (S24, if run). Clinical-Longformer was named in the plan and not run, for compute reasons. `docs/manuscript_methods_draft.md:279` already says the first half. |
| (ii) Cloud GPU under an approved plan | Nothing about the model once it has run. A new item opens: the data-use plan for credentialed notes on rented hardware, and a download of the weights. | The coverage gap of the frozen arm. The long-context question is answered on variant S and the subsample only. | Two transformers, fine-tuned under one design. Hardware and numeric precision differ between them (MPS and fp32 for one, GPU and bf16 for the other, as the draft allows), and the methods state it. Where the notes were processed is stated. |
| (iii) This Mac, fewer fits | Whether the comparison is like for like. Longformer would inherit the pooling rule chosen for Bio_ClinicalBERT and be capped at 2 epochs against 4. | As (ii), plus whether the cap or the inherited pooling explains any difference. | Two transformers, with the unequal budget spelled out. The draft's sentence that the pooling rule is "chosen the same way for both" would no longer hold and would have to change. S24 has to finish first. |

## Decision 3 — class imbalance

| option | training time | what the fusions receive |
| --- | --- | --- |
| (i) Unweighted loss, as drafted | As above. | The arm's own logit, read as a probability. The same kind of input as `tfidf|S|unweighted`, which the fusions of record use and which is the paired comparator. |
| (ii) Positive-class weight equal to the negative-to-positive ratio, with the prior correction | Unchanged per epoch: same notes, same steps. The number of epochs before stopping may differ. The ratio would be taken over training notes; it is not recorded in the draft. | A logit shifted back by the prior correction (the `weighted+corrected` form). The paired comparator stays `tfidf|S|unweighted`, so the two arms would enter the comparison under different imbalance handling unless that changes too. |
| (iii) Negative notes down-sampled by half each epoch, with a prior correction | About 45% less per training epoch (draft). On the tables above: Longformer option (iii) of decision 2 falls from 223 to about 123 training hours; Bio_ClinicalBERT at 2 epochs from 48 to about 27. Validation and prediction time do not change. | A prior-corrected logit, as in (ii). Each epoch sees a different half of the negative notes, so the fit depends on the sampling seed as well as the training seed. |

## Decision 4 — hypothesis

- None is recorded in the draft.
- If one is wanted it has to be written into the amendment before the run. One written after any S24 metric exists could not be reported as a hypothesis.
- If none is wanted, the amendment says so, as amendment (q) did.

## Decision 5 — departures from Prompt 2

The list is the draft's own. Prompt 2 is not a file in the repository, so the list could not be checked against its wording here.

| # | departure in the draft | what changing it back would involve (pilot figures) | accept | change |
| --- | --- | --- | :--: | :--: |
| 1 | The notes subsample (DEV 23,816, TEST 6,164) instead of "full scale" | All of DEV: about 61 hours per Bio_ClinicalBERT epoch, about four times that for out-of-fold predictions; about 390 hours per Longformer epoch. The draft says this would need its own amendment. | ☐ | ☐ |
| 2 | fp32 instead of bf16 on MPS | On this Mac bf16 was slower than fp32 and fp16 at most 11% faster (draft). bf16 stays the setting for a GPU that supports it. | ☐ | ☐ |
| 3 | Longformer deferred | Decision 2 above. | ☐ | ☐ |
| 4 | No hyperparameter search | Each added configuration costs a further set of fits: 48 to 97 training hours for Bio_ClinicalBERT. The draft's "same tuning budget" sentence would be rewritten. | ☐ | ☐ |
| 5 | TEST predictions from the mean of the five fold models instead of a refit on all DEV | One more fit on 100% of the subsample (4.8 hours per epoch for Bio_ClinicalBERT). It would have no validation set, so the stopping rule would need replacing. | ☐ | ☐ |

Two further departures are recorded elsewhere in the draft and not in its list: the unweighted loss, where Prompt 2 asks for a weighted loss or sampling (decision 3), and GOLD_HOLDOUT not scored (decision 1, taken).

## What is waiting on these

- Nothing runs until the amendment is committed. Implementation of S24 is a separate prompt.
- The draft's compute note says under 40 GB of disk was free. Today 101 GB is free.
- The GPU has to be free of other work for the whole run.
