# Dice Game — report reconstruction guide

`PLAN.md` stores immutable chronological history. The generated `docs/report/generated/TRACE_REPORT.md` is an index only; regenerate it with `python3 scripts/trace.py report`.

Suggested report sections:

1. **Problem & threat model (CP01):** why deterministic on-chain randomness is insecure; analyze `blockhash(block.number-1)`, `nonce`, game contract address, keccak256 and roll `%16`. Distinguish observed code from general security theory.
2. **Approach (CP02):** predictor and transaction atomicity, winning range 0–5, 0.002 ETH fee, custom errors, deploy script and controlled local attack path. Reverts still cost gas.
3. **Funds flow & security (CP03):** why prize pays RiggedRoll, owner-only withdraw and boundary tests.
4. **Experiment:** environment, reproducible commands, logs, test counts, failed attempts and fixes with Step IDs.
5. **Deployment (CP04–06):** sanitized addresses/tx hashes/URLs and verification evidence, with BLOCKED items clearly identified.
6. **Remediation:** robust randomness alternatives such as commit–reveal or a verifiable randomness oracle; do not alter provided `DiceGame.sol` for the challenge.

Include exact source paths, Git hashes and Step IDs for important claims. Never convert unverified assumptions into test results. You can quote source-level facts only after actually reading the checkout.
