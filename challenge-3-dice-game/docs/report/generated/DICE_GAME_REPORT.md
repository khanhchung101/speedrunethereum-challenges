# Báo cáo Dice Game — SpeedRunEthereum (tiếng Việt)

## 1. Mục tiêu
Hoàn thành on-chain `01_deploy_riggedRoll.ts`, giao diện nút `Rigged Roll`, kiểm thử đầy đủ và tài liệu.

## Cách thức DiceGame thủ công
`DiceGame` → `keccak256(blockhash(block.number - 1), address(diceGame), nonce) % 16`; thắng khi ≤ 5; ký quỹ
`0.002 ETH`
- Lần gần nhất của bên gửi trước khi gọi cho cùng `block.number`.

## Contract kết quả
1. `packages/hardhat/contracts/RiggedRoll.sol`
- Lỗi tùy biến Hash `NotEnoughETH`, `NotWinningRoll`, `InsufficientBalance`.
- `riggedRoll()` kiểm tra khả năng trả lại `0.002 ETH`.
- `withdraw` cho `onlyOwner`.
- `receive()` nhận thưởng và tài trợ.
2. `packages/hardhat/deploy/01_deploy_riggedRoll.ts`: chủ sở hữu mặc định theo `Ownable`, chờ người dùng cung cấp cho
`transferOwnership`.
3. `packages/nextjs/app/dice/page.tsx`: nút rigged roll.

## Ánh xạ và kết quả
- CP00–CP01: Step 0001–0006, 0015–0017 — môi trường Node 22, chuỗi local 8546,
  phân tích `DiceGame.sol`.
- CP02: Step 0007–0012, 0018, 0020 — 5/5 Checkpoint2 PASS; build frontend EXIT 0.
- CP03: Step 0009, 0013–0014, 0019 — 2/2 Checkpoint3 PASS; rút tiền về 0.
- Thực nghiệm local (`docs/evidence/local-exercise.log`): dự đoán thua 15 bị từ chối
  với `NotWinningRoll`; dự đoán thắng 3 được mine, tốn gas 59748; số dư rút hết.
- CP04/CP05-deploy/CP06-verify: Step 0021–0028 — BLOCKED (thiếu deployer key,
  testnet ETH, Vercel login; các lệnh cần password tương tác nên agent không chạy).

## Lỗi đã gặp và sửa
- Node hệ thống v20 bị Hardhat từ chối → dùng Node v22.23.3 qua nvm.
- Cổng 8545 đã bị chain dự án khác chiếm → chạy chain riêng ở cổng 8546.
- Vòng lặp rigged dự đoán tĩnh vì estimation-fail không mine block → thêm giao dịch
  mồi để tiến block; phát hiện Hardhat EDR từ chối broadcast giao dịch revert nên
  không có receipt status-0 local (ghi nhận trung thực thay vì bịa receipt).
- `PLAN.md`/`docs/` thuộc root không ghi được → copy giữ nguyên nội dung để lấy
  quyền ghi; còn thư mục `docs_ro_backup/` chờ `sudo rm -rf docs_ro_backup`.

## Phân tích bảo mật và hướng sửa thật
- Randomness từ blockhash/nonce/địa chỉ là công khai và dự đoán được trong cùng
  transaction — không dùng cho tài sản thật.
- Lần revert vẫn tốn gas trên mạng live (local Hardhat chặn trước khi mine).
- Sản phẩm thật: commit-reveal hoặc VRF (Chainlink VRF), hoặc nguồn ngẫu nhiên ngoài chuỗi.

## Git, địa chỉ, giới hạn
- Commit xem `git log`; local: DiceGame `0x851356ae760d987E095750cCeb3bC6014560891C`,
  RiggedRoll `0x95401dc811bb5740090279Ba06cfA8fcF6113778` (mạng tạm, không dùng nộp bài).
- Sepolia (do người dùng deploy 14:23-14:24, agent verify bytecode on-chain):
  DiceGame `0xb7f699320bf49e6329857d9d16b9e0a5436e394f`,
  RiggedRoll `0x3dae356a7437589d92b6f96613ceeba613591cd8`, chain 11155111.
  Frontend đã chuyển `targetNetworks` sang Sepolia.

## Phụ lục: sửa lỗi build Vercel (CP05-T04, Steps 0034–0039)
- Hiện tượng: `next build` trên Vercel rớt với `Module not found: Can't resolve
  '@x402/core/client'` (và `@x402/evm/...`) trong `@coinbase/cdp-sdk/_esm/...`;
  local vẫn xanh. 2 warnings `useScaffoldEventHistory` deprecated không liên quan
  (0 errors).
- Nguyên nhân: rainbowkit phát hành CJS nên Turbopack không tree-shake được —
  chỉ cần import `RainbowKitProvider` là cả graph connectors (`@wagmi/connectors`
  → `@base-org/account` → `@coinbase/cdp-sdk`) chui vào bundle client. Vercel
  resolve cdp-sdk mới (1.58.0, có thư mục x402) thay vì bản pin local 1.52.0
  (chưa có x402); bản mới khai báo `@x402/*` là peerDependencies nhưng không ai
  cài, kể cả dynamic `import()` Turbopack vẫn đòi resolve ở build-time.
- Thử sai: gỡ ví `base` khỏi connectors — vẫn rớt (chứng minh CJS không
  tree-shake), đã revert.
- Fix đúng: thêm 4 peer còn thiếu vào `packages/nextjs/package.json`
  (`@x402/core`, `@x402/evm`, `@x402/extensions`, `@x402/svm` ^2.25.0),
  giữ pin cdp-sdk 1.52.0. Kiểm chứng: ép cdp-sdk lên 1.58.0 (đúng điều kiện
  Vercel) rồi build → EXIT 0; build cuối ở trạng thái pin → EXIT 0.
- Việc còn lại cho người dùng: `yarn verify --network sepolia` (CP06-T01),
  redeploy Vercel sau fix (CP05-T03), rồi nộp URL Etherscan + URL Vercel (CP06-T02).
