---
name: working-with-git
description: >-
  MUST USE before doing any work in a directory inside a Git repository, including
  read-only investigation and review. Before edits or writes, resolve existing
  tracked changes with the user, then use a task branch and worktree. Commit
  meaningful attempts, preserve their history, and verify the proposed merge. Show the diff and
  request approval in natural language for the exact source and task commits.
---

# Working with Git

Protect existing work, isolate changes, and keep a faithful record of attempts.

## Language and activation

- Use the user's language for replies, questions, progress reports, and Git-related prose, including commit and merge messages. This skill's English text does not choose the working language. Keep Git commands, paths, and identifiers unchanged.
- Load this skill before any task inside a Git repository, including work started in a subdirectory or linked worktree. Read-only investigation and review may proceed without cleaning the checkout or creating a worktree.
- Apply the write workflow before editing code, documents, skills, or settings, or running commands that write into the checkout, such as generators and tests that produce files.
- On a continuation of the same task, reuse its recorded branch and worktree. Expected changes from that task are not pre-existing changes that require repeated approval. Ask about unexpected changes from another task or actor.

## 1. Resolve existing changes before writing

Inspect the starting checkout with `git status --short --branch` and review staged and unstaged changes. Check any other checkout you will update, including the source branch's checkout, before writing there.

If tracked files have uncommitted changes, stop before implementation or other writes. Show the affected paths and ask how to handle them. Offer only:

1. Stash the identified tracked changes.
2. Review and commit those changes on the user's behalf.

Wait for the user's choice. Never offer discarding changes as an option, and never reset, restore, clean, or delete existing work to make the checkout clean. Approval for the task itself is not approval to stash or commit pre-existing changes. If the user chooses a commit, inspect its diff, stage only the approved paths or hunks, and use the message requirements below. Recheck the status after handling the changes.

Untracked files may remain. Do not automatically copy, move, delete, stash, or commit them. Ask if an existing untracked file is needed in the new worktree or blocks an operation. Do not use `git add .`, `git add -A`, or stash options that sweep up unrelated or untracked files. Files deliberately created for this task may be explicitly staged and committed.

If a merge, rebase, or other unfinished Git operation is already in progress, ask how to handle it before proceeding.

## 2. Select and update the source branch

Choose the source branch in this order:

1. The branch explicitly specified by the user.
2. Local `main`.
3. Local `master`.
4. The branch currently checked out in the starting checkout.

Do not automatically choose or create a branch that exists only on a remote. An explicitly requested remote branch is an exception: resolve the exact reference and, when needed, its local tracking branch without overwriting an existing branch. Ask if the specified branch is missing or ambiguous, or if detached HEAD leaves no eligible source branch.

If the selected local branch has an upstream, update it with `git pull --ff-only` before branching, unless the user explicitly requests otherwise. Pull in a clean checkout of that source branch, never in a different branch. Use `git worktree list --porcelain` to find its checkout; if a checkout switch is needed, preserve existing work and untracked files. If no upstream is configured, do not invent one or pull from another branch.

If pulling fails because of diverging history, connectivity, authentication, or another error, stop and ask. Do not automatically merge, rebase, reset, or continue from stale commits.

Record the original repository directory, source branch name, updated source commit, task branch, and task worktree path in the session's task record. Keep the source branch name as the eventual merge target; do not substitute whichever branch is checked out later.

## 3. Create the task branch and worktree

For a new change task, create both a new branch and a new worktree from the selected, updated source commit before editing. Use this location:

```text
<original-repository-directory>/__worktrees__/<new-worktree>
```

The original repository directory is the main checkout, not a linked worktree. Locate it using Git's worktree metadata. Do not nest `__worktrees__` directories inside task worktrees. Choose unused, descriptive names; there is no required branch naming convention. Never force-reuse a branch or overwrite an existing path.

If `__worktrees__/` is not already ignored, add `/__worktrees__/` to the repository-local exclude file located with `git rev-parse --git-path info/exclude`. Preserve existing entries; do not edit the shared `.gitignore` for this purpose. This local Git setup and the approved handling of existing changes are prerequisites to creating the worktree.

For example, with an updated local `main`, use `git worktree add -b <task-branch> <original-repository-directory>/__worktrees__/<new-worktree> main`.

Run all task editing, task tests, and task-branch Git operations inside the task worktree. Use a separate isolated checkout when testing a different merge candidate in section 5. Move the harness session there when supported; otherwise set the working directory explicitly for every operation. A fresh agent session is not required. Source-branch preparation and the later approved merge run in the source branch's checkout.

## 4. Commit meaningful attempts

Commit at meaningful work boundaries without asking for approval each time: an implementation attempt, a useful experiment, a correction, or a verification-driven change. Prefer an honest record of the work over a polished history. Do not wait until the end to bundle distinct attempts into one commit, and do not create empty commits merely to meet a frequency target.

Incomplete work and failing tests may be committed. State what was tried, what was observed, and what remains broken. Do not claim that an intended fix has succeeded when it has not been verified. Inspect the staged diff and include only this task's files or hunks.

Every commit message, including a merge commit, must state all three:

1. **Purpose:** Why this commit exists.
2. **Changes:** What was changed.
3. **Problem addressed:** What the changes resolve or are intended to resolve; explicitly state unresolved outcomes or failed checks.

Use a short subject and a body when needed. Translate the labels and prose into the user's language. Do not silently amend, squash, or rebase to tidy the history.

## 5. Show the result, notify, and ask about merging

Record the current source and task tip commit IDs together. Confirm all intended changes are committed. Review the task diff and construct the proposed merge from those exact IDs before asking to merge:

- For a fast-forward, use the task tree. Otherwise, use `git merge-tree --write-tree <source-id> <task-id>` or an equivalent isolated merge without changing the source checkout. Stop on conflicts or errors. Never treat a tree printed on a failing exit as a clean merge.
- Review the difference between the source and candidate trees. A three-dot diff can stay unchanged while the source advances. Run the relevant checks on the candidate, using an isolated checkout for builds or tests. Reuse results only if they cover the same content and relevant environment. Record the tested tree ID, checks, and results alongside the commit pair.
- Show both branches and commit IDs, the changes, verification results, task worktree path, and a way to inspect the full diff. If required checks fail or cannot be verified, withhold the merge, fix and recheck within scope, or report the blocker.

Then use the user's configured notification facility, and ask in ordinary natural language whether to merge the task branch into the recorded source branch. Name both branches and identify the reviewed commits. Never use the harness's structured question tool, choice buttons, or a yes/no form for this decision: the user must be able to inspect the diff before replying. If notification is unavailable or fails, say so and still ask; do not treat silence as approval.

Always ask this merge question after a completed change task with a verified candidate, even when the task did not explicitly request a merge. A read-only task has nothing to merge. Wait for explicit approval; if declined, leave the committed work available without repeatedly asking.

## 6. Merge only after approval

Immediately before merging, confirm the target checkout is on the recorded source branch and both tips match the approved commit IDs. If either moved, invalidate approval even if the task diff is unchanged. Repeat section 5 for the new pair, show what changed and the new results, and obtain fresh approval before merging. If the target has uncommitted tracked changes, stop and ask how to handle them. Do not overwrite untracked files.

Merge the approved task commit by ID into the recorded source branch with a normal merge, allowing fast-forward when possible. Preserve all trial-and-error commits; do not squash or rebase. If Git will create a merge commit, supply a message that includes the three required points in the user's language.

If conflicts occur, stop, report the affected files and the in-progress merge state, and ask how to resolve them. Approval to merge does not authorize automatic conflict resolution, discarding changes, or automatically aborting the merge.

After merging, verify that the approved task commit is included in the source branch, compare `git rev-parse HEAD^{tree}` with the tested tree ID, and inspect status. If the result differs, report the mismatch and stop without pushing or resetting. Otherwise report the result. Do not push, delete branches, or remove worktrees unless separately requested. A stash made during preparation must remain accounted for; report its location and do not silently drop or reapply it.

## Installation

Make this directory discoverable as a skill using the harness's supported skill location. Add the following rule to an `AGENTS.md` that the harness loads for the intended repositories:

```markdown
- Before doing any work in a directory inside a Git repository, including read-only tasks, subdirectories, and linked worktrees, load and follow the `working-with-git` skill. If repository membership is unknown, first make a read-only Git check. If the harness cannot load skills, read the installed skill's `SKILL.md` directly. Apply its clean-checkout and task-worktree requirements only before edits or writes.
```

Confirm that the harness loads that `AGENTS.md` at the intended scope; its discovery and global instruction settings vary by harness. No custom invocation file is required. This is an instruction-based requirement, not a runtime enforcement hook: a skill description alone does not guarantee invocation.
