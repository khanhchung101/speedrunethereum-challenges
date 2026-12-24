#!/usr/bin/env python3
"""Append-only work log for this repo. Python 3 standard library only.

  trace.py run    C1-T02 "Official tests" --cwd challenge-1-crowdfunding -- yarn test
  trace.py record C1-T04 BLOCKED "Deploy Sepolia" "Wallet has no ETH" --next "Fund wallet"
  trace.py status | resume | verify
"""
import argparse, datetime, fcntl, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PLAN, EVIDENCE = ROOT / "PLAN.md", ROOT / "evidence"
MARK = "<!-- LOG: append only below this line -->"
STATUSES = ("STARTED", "DONE", "FAILED", "BLOCKED", "NOTE")
TASK = re.compile(r"^- `([A-Z]\d?-T\d\d)` (.+)$", re.M)
STEP = re.compile(r"^### Step (\d{4}) \| (\S+) \| ([A-Z]+) \| (.+)$", re.M)
# Values that must never reach a log: 32-byte hex keys passed as KEY=..., and API keys in URLs.
SECRET = re.compile(r"((?:PRIVATE_KEY|API_KEY|TOKEN|SECRET)\w*\s*[=:]\s*)\S+|(/v2/)[\w-]{16,}", re.I)
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")


def redact(text):
    return SECRET.sub(lambda m: (m.group(1) or m.group(2)) + "<redacted>", ANSI.sub("", text))


def load():
    text = PLAN.read_text(encoding="utf-8")
    if text.count(MARK) != 1:
        sys.exit("ERROR: PLAN.md must contain the log marker exactly once")
    head, log = text.split(MARK)
    return dict(TASK.findall(head)), STEP.findall(log)


def append(task, status, title, lines):
    with PLAN.open("a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        tasks, steps = load()
        if task not in tasks:
            sys.exit(f"ERROR: unknown task {task}")
        number = len(steps) + 1
        now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
        body = "\n".join(f"- {redact(line)}" for line in [f"Time: {now}", *lines])
        f.write(f"\n### Step {number:04d} | {task} | {status} | {redact(title)}\n\n{body}\n")
    print(f"Step {number:04d} {task} {status}: {title}")


def run(a):
    """Run a command, keep its output as evidence, and log the real exit code."""
    command = a.command
    if not command:
        sys.exit("ERROR: no command given after --")
    if a.task not in load()[0]:
        sys.exit(f"ERROR: unknown task {a.task}")
    start = time.time()
    p = subprocess.run(command, cwd=ROOT / a.cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    output = redact(p.stdout)
    EVIDENCE.mkdir(exist_ok=True)
    log = EVIDENCE / f"{a.task}-{datetime.datetime.now():%m%d-%H%M%S}.log"
    log.write_text(f"$ {redact(' '.join(command))}\n(cwd: {a.cwd})\n\n{output}\n[exit {p.returncode}]\n", encoding="utf-8")
    lines = [f"Command: `{' '.join(command)}` in `{a.cwd}`",
             f"Result: exit {p.returncode} after {time.time() - start:.0f}s", f"Evidence: `{log.relative_to(ROOT)}`"]
    counts = re.findall(r"^\s*(\d+ (?:passing|failing))\b(?=\s*(?:\(\d+m?s\)|$))", output, re.M)
    if counts:
        lines.append("Tests: " + ", ".join(counts))
    append(a.task, "DONE" if p.returncode == 0 else "FAILED", a.title, lines)
    if p.returncode:
        print("\n".join(output.splitlines()[-25:]))
    sys.exit(p.returncode)


def latest():
    tasks, steps = load()
    state = {}
    for number, task, status, title in steps:
        if status != "NOTE":
            state[task] = (status, number, title)
    return tasks, state


def verify():
    tasks, steps = load()
    for i, (number, task, status, _) in enumerate(steps, 1):
        if int(number) != i or task not in tasks or status not in STATUSES:
            sys.exit(f"ERROR: bad entry at Step {number}")
    old = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True)
    if old.returncode == 0:
        previous = old.stdout.decode().split(MARK)[-1].rstrip("\n")
        if not PLAN.read_text(encoding="utf-8").split(MARK)[-1].startswith(previous):
            sys.exit("ERROR: committed log entries were changed; the log is append-only")
    print(f"OK: {len(steps)} steps, {len(tasks)} tasks")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="action", required=True)
    for name in ("status", "resume", "verify"):
        sub.add_parser(name)
    r = sub.add_parser("run")
    r.add_argument("task"); r.add_argument("title"); r.add_argument("--cwd", default=".")
    c = sub.add_parser("record")
    c.add_argument("task"); c.add_argument("status", choices=STATUSES); c.add_argument("title"); c.add_argument("summary")
    c.add_argument("--evidence"); c.add_argument("--next")
    # Everything after the first "--" is the command to run, untouched by argparse.
    argv = sys.argv[1:]
    cut = argv.index("--") if "--" in argv else len(argv)
    a = p.parse_args(argv[:cut])
    a.command = argv[cut + 1:]
    if a.action == "run":
        run(a)
    elif a.action == "record":
        lines = [f"Summary: {a.summary}"]
        lines += [f"Evidence: {a.evidence}"] if a.evidence else []
        lines += [f"Next: {a.next}"] if a.next else []
        append(a.task, a.status, a.title, lines)
    elif a.action == "verify":
        verify()
    else:
        tasks, state = latest()
        for task, title in tasks.items():
            status, number, _ = state.get(task, ("TODO", "-", ""))
            if a.action == "status":
                print(f"{task}  {status:<8} {number:<5} {title}")
            elif status != "DONE":
                print(f"Next: {task} ({status}, step {number}) {title}")
                return
        if a.action == "resume":
            print("All tasks are DONE")


if __name__ == "__main__":
    main()
