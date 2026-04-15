---
name: full-dev-workflow
description: Orchestrates the complete development lifecycle from issue creation to closure. USE THIS SKILL when the user asks for an end-to-end workflow, says "完整工作流", "从创建issue到关闭", "开发闭环", "帮我走完整流程", or when planning work that spans issue management, implementation, PR, and closure.
allowed-tools: Bash(gh:*) Bash(git:*) Bash(npx:*) Bash(uv:*) Read Write Edit Agent
---

# Full Development Workflow

This skill ties together `github-workflow-assistant`, `issue-completion-workflow`, and the `CLAUDE.md` Multi-Agent Workflow into a single closed loop:

**Create Issue → Develop in Worktree → Open PR → Merge → Write Report → Close Issue**

## Why PR instead of direct push?

1. **Code review gate**: PRs give you (or teammates) a chance to review diffs before they hit main.
2. **CI enforcement**: GitHub Actions run on PRs; only green builds should merge.
3. **Traceability**: PR pages preserve discussion, review comments, and the full diff forever.
4. **Branch protection compatibility**: Most repos protect `main`; PR is often the only allowed path.
5. **Auto-close issues**: Putting `fixes #N` or `closes #N` in the PR description closes the linked issue automatically on merge.
6. **Safe rollback**: A bad PR can be reverted with one click on GitHub.

## Phase 1: Plan (issue / milestone / label)

If the idea isn't tracked yet, use `github-workflow-assistant` to create the necessary artifacts:

```bash
# Create an issue
gh issue create --title "feat: ..." --body "..." --label enhancement

# Or create a milestone first
gh milestone create --title "v0.3.0" --due-date 2026-05-01 --description "..."
```

Capture the issue number (e.g. `#8`).

## Phase 2: Develop

Follow the `CLAUDE.md` Multi-Agent Workflow:

1. `EnterWorktree(name="feat/issue-N-shortdesc")`
2. Implement, run tests, lint, and type-check:
   ```bash
   # Adjust to your project's test/lint commands
   pytest
   ruff check src tests
   mypy src
   # or: npm test, cargo test, go test, etc.
   ```
3. Commit with Angular style messages.

## Phase 3: Open Pull Request

Push the branch, then **open a PR** instead of pushing directly to the default branch (`main` or `master`):

```bash
git push -u origin HEAD
gh pr create --title "feat: brief summary" --body "$(cat <<'EOF'
## Summary
<!-- What changed and why -->

## Test plan
- [ ] tests pass
- [ ] lint passes
- [ ] type check passes

fixes #N
EOF
)"
```

**Required**: the PR body must contain `fixes #N` (or `closes #N`) so the issue auto-closes on merge.

Wait for CI to pass. If it fails, fix and push again.

## Phase 4: Merge

Once CI is green, merge the PR:

```bash
gh pr merge --squash --delete-branch
```

Because the PR body contains `fixes #N`, GitHub will automatically close the issue. If for some reason the issue remains open, close it manually.

## Phase 5: Completion report

Even if the issue was auto-closed by the PR merge, **still run `issue-completion-workflow`** to post a human-readable completion report on the issue summarizing:

- Implemented features
- Changes made (files / commits)
- Known pitfalls left behind
- Suggested improvements

## Pitfalls to avoid

- **Never push directly to `main`**. Always open a PR.
- **Never skip the completion report**, even if GitHub auto-closed the issue.
- **Always include `fixes #N` in the PR body** so the issue link is traceable.
- **Do not merge with failing CI**. Fix first, then merge.

## Example end-to-end prompt

> "帮我走完整流程实现 issue 8"

You should:
1. `EnterWorktree(name="feat/issue-8-skip-sync")`
2. Implement the feature, run tests/lint/mypy inside the worktree.
3. Commit and push.
4. Create a PR with `fixes #8` in the body.
5. Wait for CI green, then merge.
6. Run `issue-completion-workflow` to post a report on issue 8.
7. `ExitWorktree(remove)`.
