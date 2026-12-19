# Audit-trail record (run_2026-12-18b, Phase 3.1–3.2)

This page records what the repository's history shows, and what GitHub shows, about when rule and amendment commits were made and published. It does not decide anything: whether and how any of this is disclosed is registration and D-04/N-07, which stay open.

**Sources**
- Local: `git log`, `git cat-file`, `git diff`, the reflog of `spark-pipeline` (`.git/logs/refs/heads/spark-pipeline`) and of the remote-tracking branch (`.git/logs/refs/remotes/origin/run/2026-09-19`), `refs/original`.
- GitHub, read-only, fetched on 2026-12-18:
  - `gh api repos/kylesellers19/MIMIC_IV/events`
  - `gh api repos/kylesellers19/MIMIC_IV/activity` (all pages, plus `?ref=refs/tags/llm-gold-lock-v1` and `?activity_type=force_push`)
  - `gh api repos/kylesellers19/MIMIC_IV/commits/<sha>`
  - `…/git/refs/tags`, `…/branches` and the repository record

GitHub times are UTC. Local times carry their offset: −04:00 until 1 November, −05:00 after.

**Evidence classes used here**
- **remote-verifiable:** GitHub's own record shows it.
- **local-only:** only this clone's objects or reflog show it. Commit dates are written by the committer and are not evidence of time on their own.

## 1. The 27 November history rewrite

### 1.1 What happened

On 2026-11-27 the local branch `spark-pipeline` received three commits, then two `git filter-branch` passes:

| reflog step | before → after | what |
| --- | --- | --- |
| 1 | 3234290 → 15b7445 | commit: PySpark pipeline |
| 2 | 15b7445 → 24977a8 | commit: amendment (q) |
| 3 | 24977a8 → 149f856 | commit: amendment (q) run |
| 4 | 149f856 → 5941bcb | filter-branch: rewrite (pass 1) |
| 5 | 5941bcb → ae99aa3 | filter-branch: rewrite (pass 2) |
| 6 | ae99aa3 → 62aaba5 | commit: standalone-cluster path |
| 7 | 62aaba5 → b12c57d | commit: README |

Each original commit maps to a pass-1 and a pass-2 commit:

| original (never published) | pass 1 (`refs/original`) | pass 2 (published) | author and committer date, unchanged in all three |
| --- | --- | --- | --- |
| 15b7445 | 560acbe | 6970db3 | 2026-11-27T01:06:05−05:00 |
| 24977a8 (amendment q) | cec15c4 | b21098b | 2026-11-27T08:13:36−05:00 |
| 149f856 (q run) | 5941bcb | ae99aa3 | 2026-11-27T08:46:15−05:00 |

`refs/original/refs/heads/spark-pipeline` still points at 5941bcb. The three originals are still in this clone's object store, reachable from the reflog.

### 1.2 When

The reflog gives the rewrite entries the same time as commit 149f856: 1795787175, which is 08:46:15−05:00. `git filter-branch` sets the committer date in its environment to that of the commit it rewrites, and the reflog entry takes that time. So the reflog does not show when the rewrite actually ran.

Local bounds, local-only evidence:
- **Earliest:** after commit 149f856, which carries 08:46:15.
- **Latest:** before the push of ae99aa3. The remote-tracking reflog has that push at 09:04:46−05:00, and GitHub's activity record has it at 14:04:45Z (remote-verifiable).

### 1.3 What changed in the commit objects

Each published commit differs from its original in its tree hash, its parent (for the second and third) and therefore its own hash. Author, committer, dates and messages are unchanged. Content changes, from `git diff <original> <published>`:

| pair | files that differ | nature of every changed line |
| --- | --- | --- |
| 15b7445 → 6970db3 | `masld_spark/cohort.py`, `gates.py`, `notes.py`, `parity.py`; `tests/spark/cohort_fixture.py` | comment lines in the four modules; in the fixture, one invented test string re-wrapped across lines and reworded |
| 24977a8 → b21098b | the five above, plus `scripts/hier_bayes.py` and `scripts/run1127_hier_fusion.py` | as above, plus 3 comment banners in each of the two scripts (`# ====… HMC` became `# --- HMC`, and so on) |
| 149f856 → ae99aa3 | the five above | as above; the two scripts are identical |

Pass 1 changed the five Spark files and the two scripts' banners. Pass 2 changed only `tests/spark/cohort_fixture.py`.

**What this means for amendment (q).** The published (q) commit b21098b carries the two fitting scripts with comment banners that, in the original history, first appeared in the run commit 149f856, at 08:46. No non-comment line of either script differs between 24977a8 and b21098b (checked: no changed line outside a `#` comment).

### 1.4 What did not change

- `git diff 15b7445 6970db3 -- docs`, `git diff 24977a8 b21098b -- docs` and `git diff 149f856 ae99aa3 -- docs`: no output in any of the three. No file under `docs/` differs.
- The plan blob `docs/analysis_plan_prespecified.md` is `12a5df8d2d47…` in all six commits.
- `sql/`, the rule file, the configuration and every results file are identical between originals and published commits. They are not in the lists of changed files above.

### 1.5 What GitHub shows

| claim | GitHub | class |
| --- | --- | --- |
| The original commits were never published | `commits/15b7445`, `24977a8`, `149f856`, and the pass-1 `560acbe`, `cec15c4`, `5941bcb`: each returns "No commit found for SHA" | remote-verifiable (absence on the remote today) |
| The published commits are b21098b and ae99aa3 | `commits/b21098b` resolves; the push of 14:04:45Z moved the branch 6d97f03 → ae99aa3 | remote-verifiable |
| No force push | `activity?activity_type=force_push` returns `[]`; every recorded push's `before` equals the previous push's `after` | remote-verifiable |
| The rewrite happened before the push | Follows from the two rows above. No pre-rewrite object reached GitHub, and no push replaced published history | remote-verifiable, by inference |
| The content was the same before the rewrite | Only this clone holds the originals | local-only |

## 2. Push ordering: pre-specification and amendments (h)–(q)

"First reached the remote" is the first push whose new head has the commit as an ancestor, checked with `git merge-base --is-ancestor`. Every push in the table appears in GitHub's activity record.

| item | commit | commit date (local claim) | first reached the remote (GitHub, UTC) | push range | results or analyses in the same push? |
| --- | --- | --- | --- | --- | --- |
| Rule v1.0.0 freeze | b8855f0 | 2026-08-17 19:47 −04:00 | 2026-09-22 17:46:46Z (branch creation) | root … fede0db, 33 commits | yes: all of run_2026-09-19 |
| Rule v1.1.0 | 97954e0 | 2026-08-17 22:01 −04:00 | same push | same | yes |
| Pre-specification | e2a4e1e | 2026-09-19 12:24 −04:00 | same push | same | **yes**: the September analyses, including the locked GOLD predictions (92eaa88), are in the same push |
| GOLD-prediction lock (structured, text, fusion arms) | 92eaa88 | 2026-09-19 17:50 −04:00 | same push | same | (is itself a results commit) |
| Amendments (h)–(j) | 6338243 | 2026-10-27 13:03 −04:00 | 2026-10-27 17:13:20Z | fcd572b..5ead665, 3 commits | **yes**: preliminary LLM results 5ead665 (13:13 −04:00) |
| LLM-arm GOLD lock | 41b155f | 2026-10-27 18:11 −04:00 | 2026-10-28 00:22:08Z | 5ead665..16033d9, 3 commits | no results; the lock script and lock record |
| Amendments (k)–(o) | 2b32fde | 2026-11-10 22:20 −05:00 | 2026-11-11 03:20:48Z | 3aec3fb..2b32fde, 1 commit | **no**: pushed alone. The analyses (1e314d8) were pushed 03:32:43Z, 11 min 55 s later |
| Amendment (p) | 646a027 | 2026-11-11 07:35 −05:00 | 2026-11-11 12:35:45Z | 4e4add2..646a027, 1 commit | **no**: pushed alone. (p) is a decision about how the arm is evaluated; no analysis followed it in a later push |
| Amendment (q) | b21098b | 2026-11-27 08:13 −05:00 | 2026-11-27 14:04:45Z | 6d97f03..ae99aa3, 4 commits | **yes**: the (q) run ae99aa3 is in the same push |

Further facts:
- One push not in the earlier record: 2026-10-23 20:18:31Z, fede0db → fcd572b, 1 commit. It is the overwrite guard on the locked GOLD predictions. It carries no amendment.
- The pushes of `llm-gold-lock-v1` and of the reference-standard correction (3aec3fb, pushed 03:20:07Z, 41 s before (k)–(o)) appear only as branch moves. The tag push is not in the activity record (`activity?ref=refs/tags/llm-gold-lock-v1` returns `[]`).

**Consequence for the evidence class of "committed before".**

| amendments | what the remote can show | what the remote cannot show |
| --- | --- | --- |
| (k)–(o) and (p) | Each was public before any analysis that depends on it | — |
| Pre-specification, (h)–(j) and (q) | — | The order of amendment and results. Only commit dates and the local reflog show it, and both are local-only |

## 3. Tags

| tag | tag object | commit | tagger date (local claim) | on GitHub? |
| --- | --- | --- | --- | --- |
| `llm-gold-lock-v1` | a982371 | 41b155f | 2026-11-10 22:17:35 −05:00 | yes (`git/refs/tags` lists it) |
| `note-phenotype-v1.0.0` | 41ad829 | b8855f0 | 2026-08-17 21:34:51 −04:00 | **no** |
| `note-phenotype-v1.1.0` | 776c29f | 97954e0 | 2026-08-17 22:01:16 −04:00 | **no** |

The two rule commits have been public since 2026-09-22. The tag objects, with their tagger dates, have never been pushed. A tagger date is written by the tagger. Pushing the tags now would publish those dates, but GitHub would record the push as of the day it happens. `scripts/push_rule_tags.sh` (Phase 3.5) is written, not run.

## 4. GitHub: what it confirms, contradicts or no longer holds

| item | status | detail |
| --- | --- | --- |
| Every push time in the local remote-tracking reflog | **confirms** | All 23 entries (branch creation and 22 pushes) match an activity entry with the same new head, within 0–1 s |
| First publication on 2026-09-22 | **confirms** | Repository `created_at` 17:44:35Z; branch creation 17:46:46Z at fede0db |
| Rewrite before publication, no force push | **confirms** | §1.5 |
| README :126, "added 10 November", for the carry-over result | **contradicts**, as a matter of publication | The result reached GitHub at 05:03:06Z on 11 Nov (00:03 −05:00, 11 Nov local). Already noted in `phase3_timing_claims.md` |
| Events API as a record of the September and October pushes | **no longer holds** | `events` returns only the three pushes of 27 Nov. GitHub keeps events for 90 days, so earlier pushes are gone from it. The activity endpoint still has all 23 |
| Activity record as a record of tag pushes | **does not hold** | The tag push of `llm-gold-lock-v1` is not in it. Only `git/refs/tags` shows the tag exists, and that gives no time |
| `pushed_at` | informational | 2026-11-27T14:23:38Z, the README push; nothing pushed since |

**Caution on durability.** The activity endpoint is GitHub's current behaviour. Nothing in this repository guarantees how long it keeps entries. A copy of both responses as fetched today is in the session scratchpad. It is not in the repository, because it holds account metadata.
