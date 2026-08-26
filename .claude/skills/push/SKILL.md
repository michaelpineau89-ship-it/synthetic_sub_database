---
name: push
description: Review pending changes in this repo, commit them, and push to the current branch. Use when the user asks to "push", "commit and push", or wants their local changes reviewed and shipped.
---

# Push

Review, commit, and push the current changes in this repo.

## Steps

1. **Check state**
   - Run `git status` and `git branch --show-current` to see what's changed and confirm the current branch.
   - If there are no changes (staged, unstaged, or untracked), stop and tell the user there's nothing to commit.
   - If the current branch is `main` (or the repo's default branch), stop and ask the user to confirm before committing directly to it — don't push to the default branch without explicit confirmation.

2. **Review the code**
   - Run `git diff` (and `git diff --staged` if anything is already staged) to see the full set of changes.
   - Read through the diff for correctness issues: bugs, leftover debug code, obvious typos, secrets/credentials being added, or anything that looks incomplete.
   - If something looks wrong, flag it to the user and ask whether to proceed, fix it first, or abort. Don't silently fix substantive logic issues — just commits/pushes should not sneak in unrelated fixes.
   - If the diff is clean, move on.

3. **Stage and commit**
   - Stage the relevant changes with `git add`.
   - Write a concise commit message describing *what* changed and *why*, based on the actual diff (not a generic message). Follow the style of recent commits (`git log --oneline -5`) for tone/format.
   - End the commit message with:
     ```
     Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
     ```
   - Commit with `git commit -m "..."`.

4. **Push**
   - Push to the current branch's upstream with `git push`. If there's no upstream configured yet, use `git push -u origin <current-branch>`.
   - Report the result: what was committed (short summary + commit hash) and confirmation it was pushed, or the error if it failed.

## Notes

- Never force-push.
- Never rewrite history (`git rebase`, `git commit --amend`) as part of this flow — only plain commit + push.
- If the push is rejected (e.g. remote has diverged), stop and report the error rather than trying to force it through — let the user decide how to reconcile.
