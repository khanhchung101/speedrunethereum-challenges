# Evidence — Dice Game

Keep **sanitized, reproducible** proof grouped by checkpoint, for example:

- `cp00-environment.txt` — toolchain versions (no secrets)
- `cp01-randomness-analysis.md` — exact DiceGame algorithm, nonce, winning range
- `cp02-tests.log` — actual `yarn test --grep "Checkpoint2"` output
- `cp03-tests.log` — actual `yarn test --grep "Checkpoint3"` output
- `cp02-local-transactions.md` — contract balances, explorer/debug receipts
- `cp04-testnet-deploy.md` — public testnet addresses, tx hashes, network ID
- `cp05-frontend.md` — build and public frontend URL
- `cp06-verification.md` — verified explorer link

Do not fabricate logs. Capture only actual observed results. Do NOT include secrets, mnemonic, private keys, wallet seed, `.env` content or private RPC tokens. Keep every evidence file referenced from corresponding PLAN.md Steps.
