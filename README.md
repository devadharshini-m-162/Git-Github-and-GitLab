# Day 20 – Git and GitLab Exercises

This repository contains the three Day 20 practice sets in one GitLab project.

## Sets

### Set 1 – Payments Service Repository

Practises repository setup, meaningful commits, feature branches, merge-request review, peer comments, three-file conflict resolution, stash and restore, and reflog recovery.

### Set 2 – Healthcare Reporting Repository

Practises `develop` and feature branches, conventional commits, amend, rebase, merge commits, fast-forward merges, conflict resolution, release tagging, revert, and branching-strategy selection.

### Set 3 – Retail Pricing Engine Repository

Practises festive-discount development, merge-request review, conflict resolution, stash, cherry-pick, bisect, and weekly-release branching strategy.

## Repository layout

```text
Set 1 – Payments Service Repository/
Set 2 – Healthcare Reporting Repository/
Set 3 – Retail Pricing Engine Repository/
```

## Git workflow

```bash
git switch main
git pull origin main
git switch -c feature/name
git add .
git commit -m "type: short summary"
git push -u origin feature/name
```

Changes are reviewed through GitLab Merge Requests before merging. Check history with:

```bash
git log --oneline --graph --all
```

## GitLab Repository Link

```bash
https://gitlab.com/private_group1193951/git-exercises/
```

## Evidence

Screenshots and notes are stored inside the relevant set folder. They cover branches, commits, merge requests, reviews, conflicts, stash operations, reflog recovery, tags, revert, cherry-pick, and bisect output.
