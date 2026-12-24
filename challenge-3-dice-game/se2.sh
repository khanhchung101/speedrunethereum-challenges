#!/usr/bin/env bash
# Wizard + env wrapper cho challenge Dice Game (Scaffold-ETH 2) với Node 22 + Yarn 4.13.0,
# dùng theo từng lần gọi, KHÔNG đổi default của máy host.
# Học từ challenge7-stablecoins/se2.sh, chỉnh bước wizard theo checkpoint Dice Game.
#
# Cách dùng:
#   ./se2.sh                              # wizard: hỏi từng bước, y là làm, N là bỏ qua
#   ./se2.sh local                        # chạy local checks KHÔNG hỏi (compile, test, exercise, build)
#   ./se2.sh yarn test --grep Checkpoint2 # chạy 1 lệnh lẻ trong môi trường Node 22
#   ./se2.sh node --version
#
# Không gọi `nvm alias default` trong script này nên Node mặc định của máy giữ nguyên.
# Chạy KHÔNG sudo: ./se2.sh

set -euo pipefail

export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"

# Tìm nvm ở nhiều vị trí: $HOME trước, rồi nhà của user gốc khi sudo,
# rồi quét /home/* (máy nhiều user, nvm chỉ cài ở 1 nơi).
if [ ! -s "$NVM_DIR/nvm.sh" ]; then
  _cands=""
  if [ -n "${SUDO_USER:-}" ]; then
    _cand_home="$(getent passwd "$SUDO_USER" 2>/dev/null | cut -d: -f6)"
    [ -n "$_cand_home" ] && _cands="$_cand_home/.nvm"
  fi
  for _cand in $_cands /home/*/.nvm /root/.nvm; do
    if [ -s "$_cand/nvm.sh" ]; then
      export NVM_DIR="$_cand"
      break
    fi
  done
  unset _cands _cand _cand_home
fi

if [ ! -s "$NVM_DIR/nvm.sh" ]; then
  echo "ERROR: không tìm thấy nvm ở $NVM_DIR/nvm.sh" >&2
  exit 1
fi

# shellcheck disable=SC1091
. "$NVM_DIR/nvm.sh" 2>/dev/null || true

# Bật Node 22: thử `nvm use` trước; nếu thất bại (vd sudo lạ làm HOME lệch)
# thì dùng trực tiếp binary Node 22 đã cài, khỏi qua nvm.
if ! nvm use 22 >/dev/null 2>&1; then
  for _vdir in "$NVM_DIR"/versions/node/v22.* /home/*/.nvm/versions/node/v22.* /root/.nvm/versions/node/v22.*; do
    if [ -x "$_vdir/bin/node" ]; then
      export PATH="$_vdir/bin:$PATH"
      break
    fi
  done
  unset _vdir
fi

if ! node --version 2>/dev/null | grep -q "^v2[2-9]"; then
  echo "ERROR: không bật được Node >= 22 (đang: $(node --version 2>/dev/null || echo '?'))" >&2
  exit 1
fi

# corepack ghi cache vào $HOME. Nếu $HOME ghi không được (vd sudo lạ),
# chuyển cache về nhà chứa NVM_DIR (luôn ghi được vì nvm nằm ở đó).
if [ ! -w "${HOME:-/nonexistent}" ]; then
  _nvm_home="$(dirname "$NVM_DIR")"
  export COREPACK_HOME="$_nvm_home/.cache/node/corepack"
  unset _nvm_home
fi

corepack enable >/dev/null 2>&1 || true
if ! corepack prepare yarn@4.13.0 --activate >/dev/null 2>&1; then
  echo "ERROR: corepack prepare yarn@4.13.0 thất bại (cache: ${COREPACK_HOME:-$HOME/.cache})" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HARDHAT_ENV="$ROOT_DIR/packages/hardhat/.env"
SCAFFOLD_CONFIG="$ROOT_DIR/packages/nextjs/scaffold.config.ts"
EVIDENCE_DIR="$ROOT_DIR/docs/evidence"
cd "$ROOT_DIR"

ask() {
  local ans=""
  read -rp "$1 [y/N]: " ans || true
  [[ "$ans" =~ ^[Yy]$ ]]
}

has_env_value() {
  # $1 = KEY — true nếu KEY có giá trị non-empty trong packages/hardhat/.env
  grep -qE "^$1=.+" "$HARDHAT_ENV" 2>/dev/null
}

warn_root() {
  if [ "$(id -u)" -eq 0 ]; then
    echo "CẢNH BÁO: bạn đang chạy bằng sudo (root)."
    echo "File PLAN.md/docs/deployments tạo ra sẽ thuộc root, sau này chạy thường dễ lỗi permission."
    ask "Vẫn tiếp tục bằng sudo" || {
      echo "Đã dừng. Chạy lại không sudo: ./se2.sh"
      exit 1
    }
  fi
}

local_checks() {
  # Chạy toàn bộ kiểm tra local cho Dice Game (CP00-CP03 + build frontend).
  # Không hỏi; bước nào lỗi thì dừng ngay (set -e).
  echo "=== Local checks Dice Game ==="
  echo "==> Node: $(node --version) | Yarn: $(yarn --version)"
  mkdir -p "$EVIDENCE_DIR"
  echo "--- [1/5] compile contracts ---"
  yarn hardhat:compile
  echo "--- [2/5] Checkpoint2 + Checkpoint3 + full suite ---"
  yarn test --grep "Checkpoint2" 2>&1 | tee "$EVIDENCE_DIR/cp02-checkpoint2.log" | grep -E "passing|failing"
  yarn test --grep "Checkpoint3" 2>&1 | tee "$EVIDENCE_DIR/cp03-checkpoint3.log" | grep -E "passing|failing"
  yarn test 2>&1 | tee "$EVIDENCE_DIR/full-test.log" | grep -E "passing|failing"
  echo "--- [3/5] end-to-end exercise on local EVM ---"
  (cd packages/hardhat && npx tsx scripts/exercise-local.ts) 2>&1 | tee "$EVIDENCE_DIR/local-exercise.log" | tail -n 8
  echo "--- [4/5] production frontend build ---"
  yarn next:build 2>&1 | tee "$EVIDENCE_DIR/frontend-build.log" | tail -n 4
  echo "--- [5/5] trace verify ---"
  python3 scripts/trace.py verify
  echo "=== Local checks XONG (logs ở docs/evidence/) ==="
}

wizard() {
  echo "=== Wizard Dice Game ==="
  echo "==> Node: $(node --version) | Yarn: $(yarn --version)"
  warn_root
  echo ""

  echo "--- Bước 1: local checks (compile, Checkpoint2/3, exercise, build) ---"
  if ask "Chạy './se2.sh local'?"; then
    local_checks
  fi
  echo ""

  echo "--- Bước 2: tạo ví deployer (CP04) ---"
  if has_env_value "DEPLOYER_PRIVATE_KEY_ENCRYPTED"; then
    echo "Đã có ví trong packages/hardhat/.env, bỏ qua."
  elif ask "Chạy 'yarn generate' để tạo ví mới?"; then
    yarn generate
  fi
  echo ""

  echo "--- Bước 3: kiểm tra số dư Sepolia (CP04) ---"
  echo "Nếu chưa xin faucet (sepoliafaucet.com) thì deploy bước 4 sẽ lỗi hết gas."
  echo "Lưu ý: lệnh này quét lần lượt nhiều mạng qua RPC nên CHẬM."
  echo "Muốn nhanh thì trả lời N rồi tự xem số dư trên sepolia.etherscan.io."
  if ask "Chạy 'yarn account --network sepolia'?"; then
    yarn account --network sepolia
  fi
  echo ""

  echo "--- Bước 4: deploy contracts lên Sepolia (CP04) ---"
  if ask "Chạy 'yarn deploy --network sepolia'?"; then
    yarn deploy --network sepolia
    echo "XONG. Địa chỉ contracts ở: packages/hardhat/deployments/sepolia/"
    echo "(giữ lại địa chỉ DiceGame + RiggedRoll và tx hash để ghi PLAN.md)"
  fi
  echo ""

  echo "--- Bước 5: verify trên Etherscan (CP06) ---"
  if ! has_env_value "ETHERSCAN_API_KEY"; then
    echo "Chưa có ETHERSCAN_API_KEY (lấy miễn phí ở etherscan.io)."
    if ask "Nhập key ngay bây giờ (gõ ẩn, chỉ lưu vào .env)?"; then
      _key=""
      read -rsp "Dán ETHERSCAN_API_KEY: " _key || true
      echo ""
      if [ -n "$_key" ]; then
        printf '\nETHERSCAN_API_KEY=%s\n' "$_key" >> "$HARDHAT_ENV"
        unset _key
        echo "Đã lưu vào packages/hardhat/.env"
      fi
    fi
  fi
  if has_env_value "ETHERSCAN_API_KEY"; then
    if ask "Chạy 'yarn verify --network sepolia'?"; then
      yarn verify --network sepolia
      echo "XONG. Giữ lại URL https://sepolia.etherscan.io/address/0x... của RiggedRoll."
    fi
  else
    echo "Bỏ qua verify vì thiếu key."
  fi
  echo ""

  echo "--- Bước 6: chuyển frontend sang Sepolia + build (CP05) ---"
  if grep -q "targetNetworks: \[chains.sepolia\]" "$SCAFFOLD_CONFIG" 2>/dev/null; then
    echo "Frontend đã trỏ sepolia, bỏ qua sửa config."
  elif ask "Sửa scaffold.config.ts: targetNetworks [chains.hardhat] -> [chains.sepolia]?"; then
    sed -i 's/targetNetworks: \[chains\.hardhat\]/targetNetworks: [chains.sepolia]/' "$SCAFFOLD_CONFIG"
    grep -n "targetNetworks:" "$SCAFFOLD_CONFIG"
  fi
  if ask "Chạy 'yarn next:build' để kiểm tra build?"; then
    yarn next:build
  fi
  echo ""

  echo "--- Bước 7: deploy frontend lên Vercel (CP05) ---"
  echo "Lưu ý: Vercel CLI nằm trong project, KHÔNG gõ 'vercel login' trần."
  if ask "Đăng nhập Vercel trước ('yarn vercel:login', mở browser)?"; then
    yarn vercel:login
  fi
  if ask "Chạy 'yarn vercel --prod'?"; then
    yarn vercel --prod
    echo "XONG. Giữ lại URL Vercel public."
  fi
  echo ""

  echo "=== Hết wizard ==="
  echo "Gửi agent 3 thứ để đóng checkpoint: địa chỉ RiggedRoll + tx deploy,"
  echo "URL Etherscan, URL Vercel."
}

if [ "$#" -eq 0 ]; then
  wizard
  exit 0
fi

if [ "$1" = "local" ]; then
  warn_root
  local_checks
  exit 0
fi

exec "$@"
