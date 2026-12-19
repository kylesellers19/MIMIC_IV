#!/bin/zsh
# run_2026-12-18b, Phase 3.5 — WRITTEN, NOT RUN. Pushes the two local rule tags
# (note-phenotype-v1.0.0, note-phenotype-v1.1.0) to origin, through the push gate.
#
# Whether to push them is Kyle's decision (DECISIONS.yaml: rule_tag_push). Pushing publishes the tag
# objects with their tagger dates of 2026-08-17; GitHub records the push itself as of the day it runs.
# See docs/run_2026-12-18b/audit_trail_record.md, section 3.
#
# Default is a dry run (git push --dry-run). Only `--yes` pushes. It never pushes a branch, never
# force-pushes, never pushes any other tag, and stops on the first failed check. Nothing is piped, so no
# other command's exit status can stand in for the gate's (BLOCKERS.md of run_2026-11-10, INCIDENT I-01).
set -u
cd "$(dirname "$0")/.."

REMOTE_BRANCH="origin/run/2026-09-19"
typeset -A TAG_OBJECT TAG_COMMIT
TAG_OBJECT[note-phenotype-v1.0.0]=41ad829
TAG_COMMIT[note-phenotype-v1.0.0]=b8855f0
TAG_OBJECT[note-phenotype-v1.1.0]=776c29f
TAG_COMMIT[note-phenotype-v1.1.0]=97954e0
TAGS=(note-phenotype-v1.0.0 note-phenotype-v1.1.0)

MODE="dry"
if [ "${1:-}" = "--yes" ]; then MODE="push"; fi
echo "mode: $MODE"

git fetch -q origin || { echo "fetch failed — not pushing"; exit 2; }

for t in $TAGS; do
  # 1. the tag exists locally, is annotated, and is the object recorded on 2026-12-18
  [ "$(git cat-file -t "refs/tags/$t" 2>/dev/null)" = "tag" ] || { echo "$t: not an annotated local tag — stop"; exit 3; }
  obj=$(git rev-parse "refs/tags/$t")
  com=$(git rev-parse "refs/tags/$t^{commit}")
  case "$obj" in ${TAG_OBJECT[$t]}*) ;; *) echo "$t: tag object $obj is not the recorded ${TAG_OBJECT[$t]} — stop"; exit 3;; esac
  case "$com" in ${TAG_COMMIT[$t]}*) ;; *) echo "$t: tagged commit $com is not the recorded ${TAG_COMMIT[$t]} — stop"; exit 3;; esac
  # 2. the tagged commit is already public, so the push adds no file content, only the tag object
  git merge-base --is-ancestor "$com" "$REMOTE_BRANCH" || { echo "$t: commit $com is not on $REMOTE_BRANCH — stop"; exit 4; }
  # 3. the tag is not already on the remote (never overwrite a remote tag)
  remote=$(git ls-remote --tags origin "refs/tags/$t")
  rc=$?
  [ $rc -eq 0 ] || { echo "ls-remote failed — stop"; exit 2; }
  [ -z "$remote" ] || { echo "$t: already on origin ($remote) — stop"; exit 5; }
  echo "$t: object $obj, commit $com, on $REMOTE_BRANCH, not on origin — ok"
done

# 4. the push gate, on the branch's unpushed range and the index, must itself exit 0
zsh scripts/run0919_env.sh scripts/run1110_push_gate.py
rc=$?
if [ $rc -ne 0 ]; then
  echo "gate exit $rc — NOT pushing tags"
  exit 1
fi

if [ "$MODE" = "push" ]; then
  git push origin "refs/tags/note-phenotype-v1.0.0" "refs/tags/note-phenotype-v1.1.0"
else
  git push --dry-run origin "refs/tags/note-phenotype-v1.0.0" "refs/tags/note-phenotype-v1.1.0"
  echo "dry run only; rerun with --yes to push"
fi
