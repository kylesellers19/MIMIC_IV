# Option C — register the unrun part — files to attach

Never attach a data file (sample, frame, splits, predictions, answers): they are credentialed derivatives under the PhysioNet agreement. Their hashes are in the registration text.

| file | SHA-256 | why |
| --- | --- | --- |
| `docs/adjudication_criteria.md` (signed-off version) | hash at sign-off (Draft 1: `f9f56e07…1af02b`) | the registered criteria |
| `docs/reference_standard.md` | `28ce290835ffac73ee46dc805b9456564f26f9698a206141e111ded3f2656941 (today)` | the reference-standard design |
| `docs/adjudication/reviewer_brief.md` | `64e0e0d52b32019874a7320967cc445e8d5b7cbe3fad4c2f2cd01690a9bea964 (today)` | reviewer procedure |
| `scripts/aim1a_estimator.py` (committed version at filing) | 34cdd0c6…3f5b at `b12c57d`; 744f12ba…208d in today's working tree | the estimator, with the domain path if committed |
| `docs/run_2026-09-19/results/locked_predictions.json` | `b6e27a4b1cc41462c299f37d2c428196127fd9930ae3897be0c4c603bdbb8357` | first lock record |
| `docs/llm_gold_lock.md` | `17ea17a295ecda2834f988fb7e0f289065a95f35ee6a8c4ffc06cbd555b99269` | second lock record |
| `docs/run_2026-10-27/results/llm_gold_lock.json` | `5cbfcb52e701e5e8f8225a8d6183c1ba8d2db8b1f83e57db003afa6bacff0c09` | second lock record, machine-readable |
| `docs/run_2026-12-18b/audit_trail_record.md` | (hash at the commit that adds it) | for the unregistered part; must be committed first |
