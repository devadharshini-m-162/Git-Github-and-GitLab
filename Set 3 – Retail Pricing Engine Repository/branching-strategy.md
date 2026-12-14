# Branching Strategy

Trunk-based development fits weekly pricing releases better than GitFlow.

- Short-lived branches reduce merge conflicts.
- Frequent integration keeps the main branch deployable.
- Small pull requests are easier to review and release weekly.

GitFlow adds release and hotfix branches, which is useful for long release cycles but creates unnecessary overhead here.