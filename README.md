# Claude Code Dev Workflow Template

A reusable template for issue-driven development with Claude Code. It standardizes the full lifecycle from issue creation → PR → merge → structured completion report.

## Quick start

```bash
# Clone the template
git clone https://github.com/YOUR_USERNAME/claude-dev-workflow-template.git my-new-project
cd my-new-project

# Remove template git history and start fresh
rm -rf .git
git init
git add .
git commit -m "chore: init from claude-dev-workflow-template"
```

## What's included

### Skills (`.claude/skills/`)

- **`full-dev-workflow`** — Orchestrates the end-to-end development lifecycle:
  1. Create/plan issue
  2. Develop in isolated worktree
  3. Open PR with `fixes #N`
  4. Merge after CI passes
  5. Post structured completion report

- **`issue-completion-workflow`** — Generates and posts a structured issue completion report, then closes the issue.
  - Includes `scripts/generate_report.py` which auto-detects `origin/main` vs `origin/master`, lists commits and changed files, and produces a markdown report draft.

### Documentation

- **`CLAUDE.md`** — Project guidelines instructing Claude Code to always use the full workflow for issue-driven development.

## Customization checklist

When adopting this template, review and adjust the following for your project:

| Item | Where to change | Typical adjustment |
|------|----------------|-------------------|
| Default branch detection | `.claude/skills/issue-completion-workflow/scripts/generate_report.py` | Already auto-detects `main` / `master` |
| Test/lint commands | `.claude/skills/full-dev-workflow/SKILL.md` Phase 2 | Replace with `npm test`, `cargo test`, `pytest`, etc. |
| Report language | `.claude/skills/issue-completion-workflow/SKILL.md` + `generate_report.py` | Switch from Chinese to English (or your preferred language) |
| PR merge strategy | `.claude/skills/full-dev-workflow/SKILL.md` Phase 4 | Change `--squash` to `--merge` or `--rebase` |
| Project description | `CLAUDE.md` line 1 | Replace with your actual project name |

## Usage example

After setting up in your repo, you can ask Claude Code:

> "帮我走完整流程实现 issue 8"

Claude will:
1. Create a worktree
2. Implement and test
3. Open a PR linking `fixes #8`
4. Merge when CI is green
5. Post a completion report and close issue 8

## License

MIT (or replace with your preferred license)
