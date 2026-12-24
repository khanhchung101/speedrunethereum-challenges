---
name: dice-game-checkpoint-tracer
description: Mandatory append-only tracing of every SpeedRunEthereum Dice Game checkpoint CP00–CP06; use while analyzing randomness, implementing RiggedRoll, testing, debugging, deploying, verifying and writing reports.
---

# Dice Game — append-only checkpoint tracer

## Trigger
Always use for ANY work on this challenge. Read `AGENTS.md` and `PLAN.md` first; confirm actual project root alongside `packages/`. Review the official page before a checkpoint.

## Hard constraints
- `PLAN.md` is append-only. Never edit existing task definitions, status, entries, whitespace or step IDs. Use `trace.py record`/`trace.py task`, not manual edits.
- Global Steps are consecutive even when revisiting a completed task. Include task ID and checkpoint in each Step. Never mark DONE without concrete check evidence.
- Log failed tests, incorrect predictions, debugging and correction history. Use `CORRECTED` referring to an earlier Step for factual amendments and `REOPENED` on regressions.
- `DiceGame.sol` is a read-only vulnerable target. Implement exploit in `RiggedRoll.sol`, do not alter target or weaken provided tests.
- No real-world exploitation; only supplied challenge contract, authorized local chains and user's permitted testnet instances. Don't send mainnet funds or submit externally without valid access/authorization.
- Secret material never enters PLAN.md, generated reports, screenshots, terminal log evidence or commits.

## Checkpoint-specific evidence

| CP | Log what matters | Useful verification |
|----|------------------|---------------------|
| CP00 | Tool versions, repo root, build scripts, local RPC & UI launch, baseline Git commit | `yarn chain`, `yarn deploy`, `yarn start`, local browsing |
| CP01 | Exact keccak inputs: prev blockhash, dice contract address, nonce, `%16`; 0–5 win; 0.002 ETH fee; balances | Read-only code audit, game transactions, UI observation |
| CP02 | `receive()`, `NotEnoughETH`, `NotWinningRoll`, predicted roll, same-tx call, deploy script, tests | `yarn test --grep "Checkpoint2"` and funded local rigged roll |
| CP03 | `onlyOwner`, deploy-time owner, `InsufficientBalance`, safe `call`, edge cases | `yarn test --grep "Checkpoint3"`, other-signer revert, owner withdrawal |
| CP04 | Testnet, chain ID, sanitized RPC setup, addresses & receipts | actual deploy receipt; BLOCKED if no resources |
| CP05 | `targetNetwork`, correct deployed addresses, build output, UI wallet test, public URL | `yarn next:build` if defined, deploy result |
| CP06 | explorer verified code status, public submission URL, trace report, limitations | actual explorer link and verification response |

A reverted losing prediction still spends gas: do not describe it as gas-free. Do not blindly repeat stale snippets; inspect checked-out solidity interfaces and OpenZeppelin version.

## Workflow
1. Inspect status and source, assign existing task ID. `python3 scripts/trace.py verify && python3 scripts/trace.py status`.
2. Append `STARTED`, including what will be verified. If task missing, append it via `trace.py task` first.
3. Make focused changes. Append `PROGRESS`, naming files/functions/reason, before or after each substantial implementation action.
4. Run test/compile/UI or check. Append PASS/FAILED with command, count, observed output and evidence file. On failure, append `FAILED`, then fix, then retest; never remove the failed Step.
5. Append `DONE` only after real verified acceptance; mark `BLOCKED` for missing wallet/testnet ETH/API/hosting, and continue what is independent.
6. Run `python3 scripts/trace.py verify && python3 scripts/trace.py report`, commit meaningful changes with trace IDs, preserve Git history.
7. Briefly recap Steps added, actual tests, open risks and next checkpoint in Vietnamese.

## CLI usage

```bash
python3 scripts/trace.py record --checkpoint CP01 --task CP01-T01 --status STARTED \
  --title "Read DiceGame randomness" --summary "Inspect algorithm and nonce"
python3 scripts/trace.py record --checkpoint CP01 --task CP01-T01 --status DONE \
  --title "Randomness path reviewed" --summary "Read exact hash inputs from code" \
  --file packages/hardhat/contracts/DiceGame.sol \
  --test "Manual source review | REVIEWED | referenced line positions" \
  --next "CP01-T02"
python3 scripts/trace.py record --checkpoint CP02 --task CP02-T04 --status FAILED \
  --title "Checkpoint2 failed" --summary "Observed incorrect outcome" \
  --test "yarn test --grep Checkpoint2 | FAIL | see docs/evidence/cp02-test.log"
python3 scripts/trace.py record --checkpoint CP02 --task CP02-T04 --status PROGRESS \
  --title "Fix roll prediction" --summary "Match nonce order from DiceGame" \
  --file packages/hardhat/contracts/RiggedRoll.sol
python3 scripts/trace.py record --checkpoint CP02 --task CP02-T04 --status DONE \
  --title "Checkpoint2 validated" --summary "Correct exploit path and reverts" \
  --test "yarn test --grep Checkpoint2 | PASS | observed passing output" \
  --evidence "docs/evidence/cp02-tests.log"
python3 scripts/trace.py verify
python3 scripts/trace.py report
```

Add task only when needed:

```bash
python3 scripts/trace.py task --checkpoint CP02 --task CP02-T06 \
  --title "Investigate unexpected roll" --reason "Observed test discrepancy"
```

## Reporting rules
- `PLAN.md` = unmodifiable chronology; `docs/report/generated/TRACE_REPORT.md` = derived index, may be regenerated.
- Back conclusions with Step IDs, file paths, actual test output and Git hash. Compare expected vs observed outcome; identify assumptions.
- Write Vietnamese report sections with objective, algorithm, code changes, experiment, tests, debugging, security risks, URLs and remaining blockers.
