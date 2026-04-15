# Project Guidelines

<!-- Replace this with your actual project name and description -->

This project uses the **Claude Code full development workflow** for issue-driven development.

## Full Development Workflow (Issue → PR → Closure)

For any non-trivial work, follow the complete closed loop. This ties together `github-workflow-assistant`, `full-dev-workflow`, and `issue-completion-workflow`.

### Why PR instead of direct push?

- **Code review gate**: PRs give you (or teammates) a chance to review diffs before they hit the default branch.
- **CI enforcement**: GitHub Actions (or other CI) run on PRs; only green builds should merge.
- **Traceability**: PR pages preserve discussion, review comments, and the full diff.
- **Branch protection compatibility**: Most repos protect the default branch; PR is often the only allowed path.
- **Auto-close issues**: Putting `fixes #N` in the PR description closes the issue automatically on merge.
- **Safe rollback**: A bad PR can be reverted with one click on GitHub.

### The loop

1. **Plan** — If the task isn't tracked yet, use `github-workflow-assistant` to create the issue / milestone / label.
2. **Develop** — Use the Multi-Agent Workflow below (worktree → implement → test → commit).
3. **Open PR** — Push the branch and create a PR. The PR body **must** contain `fixes #N`.
4. **Merge** — Wait for CI green, then merge (usually `gh pr merge --squash --delete-branch`).
5. **Report** — Run `issue-completion-workflow` to post a completion report on the issue, even if GitHub already auto-closed it.

## Multi-Agent Workflow

When working on a new issue or feature while another agent may also be modifying the codebase, **always use a Git worktree** via `EnterWorktree` before making code changes.

1. Create worktree: `EnterWorktree(name="feat/issue-N-shortdesc")`
2. Do all implementation, testing, and committing inside the worktree
3. Push the branch to remote
4. **Run the `issue-completion-workflow` skill** (or the broader `full-dev-workflow` skill) to write a completion report on the issue and close it. The report must summarize:
   - **Implemented features**
   - **Changes made** (files / commits, with line numbers where helpful)
   - **Known issues / pitfalls left behind**
   - **Suggested improvements**
5. Exit the worktree when done

This prevents file conflicts and keeps parallel work isolated.
