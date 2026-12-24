#!/usr/bin/env bash
# Deploy, verify and confirm one challenge on Sepolia, logging each step to PLAN.md.
# Usage: scripts/sepolia.sh 1-crowdfunding
# Needs: a funded testnet key file (DEPLOYER_KEY_FILE) and ETHERSCAN_API_KEY + ALCHEMY_API_KEY (ENV_FILE).
set -euo pipefail
cd "$(dirname "$0")/.."
dir="challenge-$1"; id="C${1%%-*}"; trace=.claude/skills/speedrun-tracer/scripts/trace.py
set -a; source <(grep -E '^(ETHERSCAN_API_KEY|ALCHEMY_API_KEY)=' "${ENV_FILE:?set ENV_FILE}"); set +a
key="$(tr -d '[:space:]' < "${DEPLOYER_KEY_FILE:?set DEPLOYER_KEY_FILE}")"
export SCAFFOLD_ETH_DEPLOYER_PRIVATE_KEY="$key"
python3 "$trace" run "$id-T03" "Deploy Sepolia" --cwd "$dir" -- yarn deploy --network sepolia --skip-prompts
python3 "$trace" run "$id-T04" "Gửi mã nguồn lên Etherscan" --cwd "$dir" -- yarn verify --network sepolia || true
python3 "$trace" run "$id-T04" "Kiểm tra verify qua API Etherscan" -- python3 scripts/check_verified.py "$dir"
