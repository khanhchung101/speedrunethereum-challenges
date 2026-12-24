# PLAN: Lab 3 SpeedRunEthereum

Danh sách việc ở phần trên, nhật ký nối tiếp ở phần dưới. Cách dùng: `.claude/skills/speedrun-tracer/SKILL.md`.

## Việc cần làm

- `P-T01` Tạo repo, scaffold chính thức cho C0, C1, C2, C4, C5; bản sao C3
- `P-T02` Repo GitHub private
- `P-T03` Ví deploy testnet có Sepolia ETH
- `C0-T01` Tokenization: contract và test chính thức
- `C0-T02` Tokenization: deploy thử trên chain local
- `C0-T03` Tokenization: deploy Sepolia
- `C0-T04` Tokenization: verify mã nguồn
- `C0-T05` Tokenization: frontend Vercel
- `C0-T06` Tokenization: nộp trên speedrunethereum.com, có ảnh (người dùng)
- `C1-T01` Crowdfunding: contract và test chính thức
- `C1-T02` Crowdfunding: deploy thử trên chain local
- `C1-T03` Crowdfunding: deploy Sepolia
- `C1-T04` Crowdfunding: verify mã nguồn
- `C1-T05` Crowdfunding: frontend Vercel
- `C1-T06` Crowdfunding: nộp trên speedrunethereum.com, có ảnh (người dùng)
- `C2-T01` Token Vendor: contract và test chính thức
- `C2-T02` Token Vendor: deploy thử trên chain local
- `C2-T03` Token Vendor: deploy Sepolia
- `C2-T04` Token Vendor: verify mã nguồn
- `C2-T05` Token Vendor: frontend Vercel
- `C2-T06` Token Vendor: nộp trên speedrunethereum.com, có ảnh (người dùng)
- `C3-T01` Dice Game: contract và test chính thức
- `C3-T02` Dice Game: deploy thử trên chain local
- `C3-T03` Dice Game: deploy Sepolia
- `C3-T04` Dice Game: verify mã nguồn
- `C3-T05` Dice Game: frontend Vercel
- `C3-T06` Dice Game: nộp trên speedrunethereum.com, có ảnh (người dùng)
- `C4-T01` DEX: contract và test chính thức
- `C4-T02` DEX: deploy thử trên chain local
- `C4-T03` DEX: deploy Sepolia
- `C4-T04` DEX: verify mã nguồn
- `C4-T05` DEX: frontend Vercel
- `C4-T06` DEX: nộp trên speedrunethereum.com, có ảnh (người dùng)
- `C5-T01` Oracles: contract và test chính thức
- `C5-T02` Oracles: deploy thử trên chain local
- `C5-T03` Oracles: deploy Sepolia
- `C5-T04` Oracles: verify mã nguồn
- `C5-T05` Oracles: frontend Vercel
- `C5-T06` Oracles: nộp trên speedrunethereum.com, có ảnh (người dùng)
- `R-T01` Báo cáo cá nhân 23120282.pdf
- `R-T02` Tải báo cáo cá nhân lên Drive
- `G-T01` Nhóm: demo tấn công oracle và bản sửa cho MyUSD
- `G-T02` Nhóm: báo cáo v3, tối đa 20 trang
- `G-T03` Nhóm: tải báo cáo, source, hướng dẫn demo lên Drive

## Nhật ký

<!-- LOG: append only below this line -->

### Step 0001 | P-T01 | DONE | Repo và scaffold

- Time: 2026-12-24T17:58:14+07:00
- Summary: 5 scaffold chính thức bằng create-eth (challenge-*), C3 lấy từ git archive của blockchain-challenge3-dice-game; bản gốc không đổi

### Step 0002 | C4-T01 | DONE | Test chính thức

- Time: 2026-12-24T17:58:24+07:00
- Command: `timeout 200 yarn test` in `challenge-4-dex`
- Result: exit 0 after 2s
- Evidence: `evidence/C4-T01-1224-175824.log`
- Tests: 12 passing

### Step 0003 | C0-T01 | DONE | Test chính thức

- Time: 2026-12-24T17:58:24+07:00
- Command: `timeout 200 yarn test` in `challenge-0-tokenization`
- Result: exit 0 after 2s
- Evidence: `evidence/C0-T01-1224-175824.log`
- Tests: 3 passing

### Step 0004 | C2-T01 | DONE | Test chính thức

- Time: 2026-12-24T17:58:24+07:00
- Command: `timeout 200 yarn test` in `challenge-2-token-vendor`
- Result: exit 0 after 2s
- Evidence: `evidence/C2-T01-1224-175824.log`
- Tests: 13 passing

### Step 0005 | C1-T01 | DONE | Test chính thức

- Time: 2026-12-24T17:58:26+07:00
- Command: `timeout 200 yarn test` in `challenge-1-crowdfunding`
- Result: exit 0 after 2s
- Evidence: `evidence/C1-T01-1224-175826.log`
- Tests: 15 passing

### Step 0006 | C3-T01 | DONE | Test chính thức

- Time: 2026-12-24T17:58:26+07:00
- Command: `timeout 200 yarn test` in `challenge-3-dice-game`
- Result: exit 0 after 2s
- Evidence: `evidence/C3-T01-1224-175826.log`
- Tests: 8 passing

### Step 0007 | C5-T01 | DONE | Test chính thức

- Time: 2026-12-24T17:58:27+07:00
- Command: `timeout 200 yarn test` in `challenge-5-oracles`
- Result: exit 0 after 4s
- Evidence: `evidence/C5-T01-1224-175827.log`
- Tests: 81 passing

### Step 0008 | C0-T02 | DONE | Deploy local

- Time: 2026-12-24T17:58:44+07:00
- Command: `timeout 90 yarn deploy` in `challenge-0-tokenization`
- Result: exit 0 after 4s
- Evidence: `evidence/C0-T02-1224-175844.log`

### Step 0009 | C1-T02 | DONE | Deploy local

- Time: 2026-12-24T17:58:49+07:00
- Command: `timeout 90 yarn deploy` in `challenge-1-crowdfunding`
- Result: exit 0 after 5s
- Evidence: `evidence/C1-T02-1224-175849.log`

### Step 0010 | C2-T02 | DONE | Deploy local

- Time: 2026-12-24T17:58:55+07:00
- Command: `timeout 90 yarn deploy` in `challenge-2-token-vendor`
- Result: exit 0 after 7s
- Evidence: `evidence/C2-T02-1224-175855.log`

### Step 0011 | C4-T02 | DONE | Deploy local

- Time: 2026-12-24T17:59:02+07:00
- Command: `timeout 90 yarn deploy` in `challenge-4-dex`
- Result: exit 0 after 7s
- Evidence: `evidence/C4-T02-1224-175902.log`

### Step 0012 | C5-T02 | DONE | Deploy local

- Time: 2026-12-24T17:59:31+07:00
- Command: `timeout 90 yarn deploy` in `challenge-5-oracles`
- Result: exit 0 after 30s
- Evidence: `evidence/C5-T02-1224-175931.log`

### Step 0013 | C3-T02 | FAILED | Deploy local

- Time: 2026-12-24T17:59:34+07:00
- Command: `timeout 90 yarn workspace @se-2/hardhat exec hardhat deploy` in `challenge-3-dice-game`
- Result: exit 1 after 3s
- Evidence: `evidence/C3-T02-1224-175934.log`

### Step 0014 | C3-T02 | NOTE | Nguyên nhân lỗi Step 0013

- Time: 2026-12-24T17:59:54+07:00
- Summary: hardhat-deploy bản cũ của C3 hỏi xác nhận giá gas, không chạy được khi không có terminal; thêm --skip-prompts

### Step 0015 | C3-T02 | DONE | Deploy local

- Time: 2026-12-24T17:59:56+07:00
- Command: `timeout 60 yarn workspace @se-2/hardhat exec hardhat deploy --skip-prompts` in `challenge-3-dice-game`
- Result: exit 0 after 2s
- Evidence: `evidence/C3-T02-1224-175956.log`
