#!/usr/bin/env python3
"""Generate a completion report for a GitHub issue based on recent git history."""

import argparse
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"Error running {' '.join(cmd)}:\n{result.stderr}")
    return result.stdout.strip()


def get_issue_title(issue: str, repo: str | None) -> str:
    args = ["gh", "issue", "view", issue, "--json", "title", "-q", ".title"]
    if repo:
        args.extend(["--repo", repo])
    return run(args)


def detect_default_remote_ref() -> str:
    """Try to detect whether the remote default branch is origin/main or origin/master."""
    for ref in ["origin/main", "origin/master"]:
        result = subprocess.run(["git", "rev-parse", "--verify", ref], capture_output=True, text=True)
        if result.returncode == 0:
            return ref
    # Fallback: assume main
    return "origin/main"


def get_commits_since(base: str) -> list[str]:
    out = run(["git", "log", f"{base}..HEAD", "--oneline", "--no-merges"])
    if not out:
        return []
    return out.splitlines()


def get_changed_files(base: str) -> list[str]:
    out = run(["git", "diff", f"{base}..HEAD", "--name-only"])
    if not out:
        return []
    return out.splitlines()


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate issue completion report")
    parser.add_argument("--issue", required=True, help="Issue number")
    parser.add_argument("--repo", default=None, help="Owner/repo slug (optional)")
    parser.add_argument("--base", default=None, help="Base ref to compare against (default: auto-detect origin/main or origin/master)")
    parser.add_argument("--output", default="report.md", help="Output file path")
    args = parser.parse_args()

    base = args.base or detect_default_remote_ref()

    try:
        title = get_issue_title(args.issue, args.repo)
    except SystemExit:
        title = "未知标题"

    commits = get_commits_since(base)
    files = get_changed_files(base)

    commit_lines = "\n".join(f"- {c}" for c in commits) if commits else "- （无单独提交记录）"
    file_lines = "\n".join(f"- `{f}`" for f in files) if files else "- （无文件变更）"

    report = f"""## 完成报告

**Issue**: #{args.issue} {title}
**完成时间**: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}

### 实现的功能
- （待补充：实现了哪些功能点）

### 进行的更改
**提交记录**:
{commit_lines}

**变更文件**:
{file_lines}

### 留下的坑 / 已知问题
- （待补充：边界情况、临时方案、未覆盖的测试等）

### 后续改进建议
- （待补充：性能优化、重构建议、文档补充等）
"""

    output_path = Path(args.output)
    output_path.write_text(report, encoding="utf-8")
    print(f"Report written to {output_path.resolve()}")
    print("\n--- 报告预览 ---\n")
    print(report)


if __name__ == "__main__":
    main()
