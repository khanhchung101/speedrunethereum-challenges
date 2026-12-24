#!/usr/bin/env python3
"""Append-only checkpoint journal and report index, Python 3 stdlib only."""
from __future__ import annotations

import argparse
import fcntl
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "PLAN.md"
REPORT = ROOT / "docs/report/generated/TRACE_REPORT.md"
SENTINEL = "<!-- TRACE_LOG_START -->"
STEP_RE = re.compile(r"(?m)^## Step (\d{4,}) — (CP\d{2}) — ([A-Z_]+) — ([^\n]+)$")
TASK_RE = re.compile(r"(?m)^- `(?P<id>CP\d{2}-T\d{2,})` (?P<title>.+)$")
NON_STATE_EVENTS = {"TASK_ADDED", "NOTE", "CORRECTED"}
ALL_STATUSES = {
    "STARTED", "PROGRESS", "VERIFIED", "DONE", "BLOCKED", "FAILED",
    "REOPENED", "CORRECTED", "NOTE", "TASK_ADDED",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def clean(value: str) -> str:
    return " ".join(value.strip().splitlines()).replace("\r", " ")


def time_now() -> str:
    try:
        return datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).isoformat(timespec="seconds")
    except Exception:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")


def git(*arguments: str) -> str:
    result = subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else "not available"


def read_plan() -> str:
    if not PLAN.exists():
        fail("PLAN.md is missing. Run the kit installer from the downloaded bundle first.")
    contents = PLAN.read_text(encoding="utf-8")
    if SENTINEL not in contents:
        fail("PLAN.md missing TRACE_LOG_START marker; never reconstruct from scratch.")
    return contents


def known_tasks(text: str) -> dict[str, str]:
    found = {m.group("id"): m.group("title") for m in TASK_RE.finditer(text)}
    # Dynamically-added tasks live only in event entries (not the baseline register).
    for m in re.finditer(r"(?m)^- New task: `(CP\d{2}-T\d{2,})` — ([^\n]+)$", text):
        found[m.group(1)] = m.group(2)
    return found


def parse_steps(text: str) -> list[dict[str, str | int]]:
    matches = list(STEP_RE.finditer(text))
    steps = []
    for i, item in enumerate(matches):
        body = text[item.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
        fields = {}
        for match in re.finditer(r"(?m)^- ([A-Za-z][A-Za-z /-]+):\s*(.*)$", body):
            key, val = match.groups()
            fields.setdefault(key, val)
        steps.append({
            "number": int(item.group(1)), "checkpoint": item.group(2),
            "status": item.group(3), "title": item.group(4),
            "task": fields.get("Task", "").strip("`"),
            "recorded": fields.get("Recorded", ""), "summary": fields.get("Summary", ""),
            "tests": fields.get("Validation", ""),
        })
    return steps


def verify_structure(data: str) -> tuple[int, int]:
    if data.count(SENTINEL) != 1:
        fail("PLAN.md must contain exactly one trace-log marker")
    start = data.index(SENTINEL) + len(SENTINEL)
    section = data[start:]
    steps = parse_steps(section)
    if re.search(r"(?m)^## Step\s", section) and len(steps) != len(re.findall(r"(?m)^## Step\s", section)):
        fail("Malformed Step header(s) detected")
    tasks = known_tasks(data)
    for i, step in enumerate(steps, 1):
        if step["number"] != i:
            fail(f"Step IDs must be sequential. Expected {i:04d}, found {step['number']:04d}")
        if step["status"] not in ALL_STATUSES:
            fail(f"Unknown Step status {step['status']!r}")
        task = str(step["task"])
        if task not in tasks:
            fail(f"Step {i:04d} references unknown task {task!r}")
        if task[:4] != step["checkpoint"]:
            fail(f"Step {i:04d} task and checkpoint mismatch")
        if not step["recorded"] or not step["summary"]:
            fail(f"Step {i:04d} is missing recorded time or summary")
    return len(steps), len(tasks)


def git_plan_baseline() -> bytes | None:
    proc = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True)
    return proc.stdout if proc.returncode == 0 else None


def staged_plan() -> bytes | None:
    proc = subprocess.run(["git", "show", ":PLAN.md"], cwd=ROOT, capture_output=True)
    return proc.stdout if proc.returncode == 0 else None


def verify(staged: bool = False) -> None:
    current = staged_plan() if staged else PLAN.read_bytes()
    if current is None:
        fail("No staged PLAN.md; stage the log (`git add PLAN.md`) before committing")
    try:
        text = current.decode("utf-8")
    except UnicodeDecodeError:
        fail("PLAN.md is not UTF-8")
    step_count, task_count = verify_structure(text)
    previous = git_plan_baseline()
    if previous is not None and not current.startswith(previous):
        fail("Append-only violation: PLAN.md is not a byte-for-byte extension of committed PLAN.md")
    print(f"OK: append-only check passed ({step_count} Steps, {task_count} tasks; "
          f"{'staged' if staged else 'worktree'} view).")


def event_lines(args: argparse.Namespace, new_task: bool = False) -> str:
    status = "TASK_ADDED" if new_task else args.status
    subject = clean(args.title)
    summary = clean(args.reason) if new_task else clean(args.summary)
    lines = [
        f"- Recorded: {time_now()}",
        f"- Task: `{args.task}`",
        f"- Summary: {summary}",
    ]
    if new_task:
        lines.append(f"- New task: `{args.task}` — {subject}")
    else:
        if args.why:
            lines.append(f"- Why: {clean(args.why)}")
        if args.ref_step is not None:
            lines.append(f"- Refers to: Step {args.ref_step:04d}")
        if args.change:
            lines.append("- Changes:")
            lines.extend(f"  - {clean(c)}" for c in args.change)
        if args.file:
            lines.append("- Files:")
            lines.extend(f"  - `{clean(f)}`" for f in args.file)
        if args.test:
            lines.append("- Validation: " + " | ".join(clean(v) for v in args.test))
        else:
            lines.append("- Validation: NOT_RUN — not asserted by this event")
        if args.evidence:
            lines.append("- Evidence:")
            lines.extend(f"  - `{clean(f)}`" for f in args.evidence)
        if args.next:
            lines.append(f"- Next: {clean(args.next)}")
    lines.append(f"- Git HEAD: `{git('rev-parse', '--short=12', 'HEAD')}`")
    return status, subject, "\n".join(lines)


def append_event(args: argparse.Namespace, new_task: bool = False) -> None:
    if not re.fullmatch(r"CP0[0-6]", args.checkpoint):
        fail("--checkpoint must be between CP00 and CP06")
    if not re.fullmatch(r"CP\d{2}-T\d{2,}", args.task):
        fail("--task must look like CP02-T01")
    if args.task[:4] != args.checkpoint:
        fail("task ID must belong to checkpoint")
    if not clean(args.title):
        fail("--title cannot be empty")
    if not (clean(args.reason) if new_task else clean(args.summary)):
        fail("summary/reason cannot be empty")
    if not new_task and args.status in ("DONE", "VERIFIED"):
        if not args.test:
            fail("DONE/VERIFIED require --test with real verification evidence")
        if not any(re.search(r"\b(PASS|REVIEWED|VERIFIED)\b", t, re.I) for t in args.test):
            fail("DONE/VERIFIED --test must explicitly identify a PASS, REVIEWED or VERIFIED check")
        if any(re.search(r"\b(FAIL|NOT_RUN)\b", t, re.I) for t in args.test):
            fail("Cannot mark DONE/VERIFIED with FAIL or NOT_RUN verification")
    if not new_task and args.status == "TASK_ADDED":
        fail("Use `trace.py task` to create a TASK_ADDED event")
    if not PLAN.exists():
        fail("PLAN.md not found")
    status, title, body = event_lines(args, new_task)
    with PLAN.open("a+", encoding="utf-8") as file:
        fcntl.flock(file.fileno(), fcntl.LOCK_EX)
        try:
            file.seek(0)
            old = file.read()
            verify_structure(old)
            registered = known_tasks(old)
            if new_task and args.task in registered:
                fail(f"Task {args.task} already exists; cannot reuse task ID")
            if not new_task and args.task not in registered:
                fail(f"Unknown task {args.task}; create it with `trace.py task` first")
            n = len(parse_steps(old.split(SENTINEL, 1)[1])) + 1
            if getattr(args, "ref_step", None) is not None and not (1 <= args.ref_step < n):
                fail(f"Referenced Step {args.ref_step:04d} must already exist")
            block = ("\n" if not old.endswith("\n") else "") + (
                f"\n## Step {n:04d} — {args.checkpoint} — {status} — {title}\n\n{body}\n"
            )
            file.seek(0, 2)
            file.write(block)
            file.flush()
        finally:
            fcntl.flock(file.fileno(), fcntl.LOCK_UN)
    print(f"Appended Step {n:04d} | {args.checkpoint} | {status} | {args.task}")


def status() -> None:
    source = read_plan()
    verify_structure(source)
    tasks = known_tasks(source)
    latest = {}
    for step in parse_steps(source.split(SENTINEL, 1)[1]):
        if str(step["status"]) not in NON_STATE_EVENTS:
            latest[str(step["task"])] = (str(step["status"]), int(step["number"]))
    print(f"{'TASK':<12} {'STATUS':<13} {'LAST STEP':<10} TITLE")
    for ident, title in tasks.items():
        state, num = latest.get(ident, ("TODO", 0))
        print(f"{ident:<12} {state:<13} {('Step '+str(num).zfill(4)) if num else '-':<10} {title}")


def report() -> None:
    source = read_plan()
    verify_structure(source)
    tasks = known_tasks(source)
    steps = parse_steps(source.split(SENTINEL, 1)[1])
    bycp: dict[str, list[dict[str, str | int]]] = defaultdict(list)
    latest = {}
    for step in steps:
        bycp[str(step["checkpoint"])].append(step)
        if str(step["status"]) not in NON_STATE_EVENTS:
            latest[str(step["task"])] = step
    out = [
        "# Dice Game — generated checkpoint trace index", "",
        "> **Derived report, not the audit log.** Rebuild with `python3 scripts/trace.py report`. "
        "Do not rewrite history: `PLAN.md` is the append-only source of truth.", "",
        f"Generated: {time_now()}", f"Total recorded Steps: **{len(steps)}**", "",
    ]
    for cp in [f"CP{i:02d}" for i in range(7)]:
        out.extend([f"## {cp}", "", "| Task | Latest state | Last step |", "|---|---|---|"])
        for ident, title in tasks.items():
            if not ident.startswith(cp + "-"):
                continue
            step = latest.get(ident)
            out.append(f"| `{ident}` — {title.replace('|', '/')} | "
                       f"{str(step['status']) if step else 'TODO'} | "
                       f"{'Step '+str(step['number']).zfill(4) if step else '—'} |")
        out.extend(["", "### Timeline", ""])
        if not bycp[cp]:
            out.append("No recorded Steps yet.")
        for item in bycp[cp]:
            out.append(f"- **Step {int(item['number']):04d}** · {item['recorded']} · "
                       f"`{item['task']}` · **{item['status']}** · {item['title']}: "
                       f"{item['summary']} · Validation: {item['tests'] or 'not recorded'}")
        out.append("")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Generated {REPORT.relative_to(ROOT)} from {len(steps)} recorded Steps")


def main() -> None:
    p = argparse.ArgumentParser(description="Append-only Dice Game checkpoint tracing")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="Print inferred latest status by task")
    checker = sub.add_parser("verify", help="Validate Step sequence and git append-only rule")
    checker.add_argument("--staged", action="store_true", help="Verify staged PLAN.md against HEAD, for pre-commit")
    sub.add_parser("report", help="Regenerate derived checkpoint index")
    record = sub.add_parser("record", help="Append a historical Step to PLAN.md")
    record.add_argument("--checkpoint", required=True)
    record.add_argument("--task", required=True)
    record.add_argument("--status", required=True, choices=sorted(ALL_STATUSES - {"TASK_ADDED"}))
    record.add_argument("--title", required=True)
    record.add_argument("--summary", required=True)
    record.add_argument("--why")
    record.add_argument("--change", action="append")
    record.add_argument("--file", action="append")
    record.add_argument("--test", action="append")
    record.add_argument("--evidence", action="append")
    record.add_argument("--next")
    record.add_argument("--ref-step", type=int)
    task = sub.add_parser("task", help="Append a new task declaration without editing register")
    task.add_argument("--checkpoint", required=True)
    task.add_argument("--task", required=True)
    task.add_argument("--title", required=True)
    task.add_argument("--reason", required=True)
    a = p.parse_args()
    if a.command == "status":
        status()
    elif a.command == "verify":
        verify(a.staged)
    elif a.command == "report":
        report()
    elif a.command == "record":
        append_event(a)
    elif a.command == "task":
        append_event(a, new_task=True)


if __name__ == "__main__":
    main()
