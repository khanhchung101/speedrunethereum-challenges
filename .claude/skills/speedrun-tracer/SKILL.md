---
name: speedrun-tracer
description: Work log for the SpeedRunEthereum lab repo. Use when continuing, debugging or reporting on challenges 0-5 or the group stablecoin demo in this repo, or when asked what is done, what failed, or what comes next.
---

# SpeedRun tracer

`PLAN.md` holds the task list and an append-only log. `evidence/` holds the raw output of each command.

1. Start with `python3 .claude/skills/speedrun-tracer/scripts/trace.py resume` to find the next open task, and read its latest log entries in `PLAN.md`.
2. Run anything worth keeping through `trace.py run TASK "title" --cwd DIR -- COMMAND`. It saves the output, removes keys, and logs the real exit code as DONE or FAILED.
3. Use `trace.py record TASK STATUS "title" "summary"` for things that are not a command, such as a wait on the user (BLOCKED) or the cause of a failure (NOTE).
4. Run `trace.py verify` before every commit.

Rules:

- Never edit or delete a log entry. Correct a mistake with a new NOTE.
- Never change an official test to make it pass. Extra tests go in a separate `*.extra.ts` file.
- After three different failed fixes, record BLOCKED with what was tried, then go on to the next challenge.
- The deployer key stays in `~/.config/speedrun-testnet/`, outside the repo. Use Sepolia and local chains only.
- Record a challenge as submitted only when there is a screenshot of it.
