---
name: issue-completion-workflow
description: Standardizes the post-implementation workflow for GitHub issues. USE THIS SKILL whenever an issue has been implemented and needs a completion report, or when the user says things like "完成这个issue", "关闭issue", "issue做完了", "写完成报告", or when following the Multi-Agent Workflow in CLAUDE.md steps 4-5.
allowed-tools: Bash(gh:*) Bash(git:*) Bash(python:*) Read Write Edit
---

# Issue Completion Workflow

This skill ensures every closed issue gets a structured completion report summarizing what was done, what changed, known pitfalls, and future improvements.

## When to use

- After a PR is merged and the linked issue is closed (or needs closing).
- When the user explicitly asks to close an issue or write a completion report.
- When an implementation task is fully done (tests pass, code pushed/merged).

## Steps

### 1. Verify code is merged (or pushed)

If the work was done via PR (recommended), confirm the PR is merged:

```bash
gh pr view --json state,mergeCommit
```

If merged via `fixes #N` in the PR body, GitHub may have already auto-closed the issue. **Still write the report** — see step 4.

If you are in the direct-push path (legacy), ensure the branch is pushed:

```bash
git branch -vv | grep '*'
git log --oneline origin/main..HEAD
# or: git log --oneline origin/master..HEAD
```

### 2. Gather issue context

Get the issue title and any existing discussion:

```bash
gh issue view <ISSUE_NUMBER> --json number,title,body,url
```

### 3. Generate the completion report

Use the bundled script to build a draft from recent commits and changed files:

```bash
python .claude/skills/issue-completion-workflow/scripts/generate_report.py --issue <ISSUE_NUMBER> --repo <OWNER/REPO>
```

If the repo is implicit (you are inside the repo), you can omit `--repo`.

The script outputs a markdown report to stdout. Save it to a file, review it, and edit as needed.

### 4. Post the report and close the issue (if still open)

Comment on the issue with the finalized report:

```bash
gh issue comment <ISSUE_NUMBER> --body-file report.md
```

If the issue is still open, close it:

```bash
gh issue close <ISSUE_NUMBER>
```

If it should be closed as **not planned**, use:

```bash
gh issue close <ISSUE_NUMBER> --reason "not planned"
```

## Report template

If you are writing the report manually instead of using the script, follow this structure:

```markdown
## 完成报告

### 实现的功能
- （简明列出该 issue 要求的功能点，逐条说明是否完成）

### 进行的更改
- **文件/模块**: 具体改动概述
- 可附关键行号或函数名，例如 `src/foo.py:42`

### 留下的坑 / 已知问题
- （边界情况、未覆盖的测试、临时方案、依赖外部条件等）

### 后续改进建议
- （性能优化、代码重构、UI/UX 改进、文档补充等）
```

## Pitfalls to avoid

- **Do not close the issue silently**. Always post a report before closing unless the user explicitly asks to skip it.
- **Do not guess at file paths or line numbers**. Use `git diff` or `Read` to verify before writing them into the report.
- **Keep the report in Chinese** if the issue itself is in Chinese, so the project history stays consistent.
- **If tests are failing**, do not mark the task or issue as complete. Fix the failures first.
- **Even if a PR with `fixes #N` already auto-closed the issue, still post the report**. The auto-close only links the PR; the completion report adds human-readable context.

## Example

User: "Issue #5 做完了，帮我关一下"

You should run:

```bash
python .claude/skills/issue-completion-workflow/scripts/generate_report.py --issue 5
```

Review the output, then:

```bash
gh issue comment 5 --body-file report.md
gh issue close 5
```

If the generated report is missing nuance (e.g., a subtle bug or a future improvement you already discussed with the user), edit `report.md` before posting.
