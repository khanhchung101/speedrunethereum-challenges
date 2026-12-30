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

### Step 0016 | P-T02 | DONE | Repo private

- Time: 2026-12-24T18:00:29+07:00
- Summary: Đã push main lên github.com/khanhchung101/speedrunethereum-challenges (private)

### Step 0017 | C3-T04 | DONE | Verify RiggedRoll trên Sourcify

- Time: 2026-12-24T18:00:36+07:00
- Command: `timeout 80 yarn verify --network sepolia sourcify` in `challenge-3-dice-game`
- Result: exit 0 after 6s
- Evidence: `evidence/C3-T04-1224-180036.log`

### Step 0018 | C3-T04 | FAILED | Đính chính Step 0017

- Time: 2026-12-24T18:00:54+07:00
- Summary: rocketh-verify trả exit 0 nhưng API Sourcify cũ trả HTML nên không verify được gì; Sourcify vẫn báo match null. Từ giờ kết quả verify phải kiểm tra bằng API, không dựa vào exit code

### Step 0019 | C3-T04 | DONE | Gửi verify lên Etherscan

- Time: 2026-12-24T18:01:24+07:00
- Command: `timeout 90 yarn verify --network sepolia etherscan` in `challenge-3-dice-game`
- Result: exit 0 after 4s
- Evidence: `evidence/C3-T04-1224-180124.log`

### Step 0020 | C3-T04 | NOTE | Xác nhận verify

- Time: 2026-12-24T18:02:52+07:00
- Summary: API getsourcecode của Etherscan trả mã nguồn cho cả DiceGame và RiggedRoll trên Sepolia

### Step 0021 | C3-T03 | DONE | Đã deploy từ 14/10/2026

- Time: 2026-12-24T18:02:52+07:00
- Summary: DiceGame 0xb7f699320bf49e6329857d9d16b9e0a5436e394f, RiggedRoll 0x3dae356a7437589d92b6f96613ceeba613591cd8; đã kiểm tra owner() và số dư qua RPC

### Step 0022 | C3-T05 | DONE | Web còn hoạt động

- Time: 2026-12-24T18:02:52+07:00
- Summary: https://blockchain-challenge3-dice-game.vercel.app trả HTTP 200 ngày 24/12/2026

### Step 0023 | P-T03 | BLOCKED | Chờ nạp Sepolia ETH

- Time: 2026-12-24T18:02:52+07:00
- Summary: Ví testnet 0xbbc38609EC3F9e6495De18B4aAdD78dE26dCB70E số dư 0; mọi deploy Sepolia phụ thuộc bước này
- Next: Người dùng nạp ETH từ faucet

### Step 0024 | G-T01 | DONE | Demo tấn công oracle và SafeOracle

- Time: 2026-12-24T18:10:08+07:00
- Summary: 50/50 test đạt (45 gốc, 5 mở rộng). Lời 4,272 ETH với oracle gốc, bị hoàn tác với SafeOracle. Hợp đồng gốc không đổi.
- Evidence: evidence/G-T01-demo.log, evidence/G-T01-test.log

### Step 0025 | G-T02 | DONE | Báo cáo v3

- Time: 2026-12-24T18:10:08+07:00
- Summary: 18 trang, thêm mục 4.6 và Bảng 7-8, thay số tính toán bằng số đo. v2 giữ nguyên. Trang bìa còn chờ danh sách thành viên.
- Next: Người dùng xác nhận thành viên và duyệt v3, sau đó xuất PDF

### Step 0026 | G-T03 | NOTE | Tải source lên Drive nhóm

- Time: 2026-12-24T18:10:08+07:00
- Summary: Đã tải lab03-stablecoin-source.zip (có HUONG_DAN_DEMO.md) và v3. Chưa có PDF cuối vì trang bìa chưa đủ tên.
- Next: Xuất PDF sau khi điền trang bìa

### Step 0027 | P-T03 | BLOCKED | Kiểm tra lại ví testnet

- Time: 2026-12-24T18:10:08+07:00
- Summary: Số dư vẫn bằng 0. Đã có scripts/sepolia.sh để deploy, verify và kiểm tra API ngay khi có tiền.
- Next: Nạp 0,05 Sepolia ETH vào 0xbbc38609EC3F9e6495De18B4aAdD78dE26dCB70E

### Step 0028 | C3-T06 | NOTE | Người dùng báo challenge 3 được chấp nhận

- Time: 2026-12-30T19:59:33+07:00
- Summary: Người dùng báo ngày 30/12/2026 rằng speedrunethereum.com đã accept challenge 3. Chưa có ảnh nên chưa ghi DONE.
- Next: Người dùng gửi ảnh portfolio

### Step 0029 | C3-T06 | NOTE | Xác nhận qua trang portfolio công khai

- Time: 2026-12-30T20:02:40+07:00
- Summary: https://speedrunethereum.com/builders/0x9EFf5aFeeD5B64653C0d2ec94016E94b5e6d00bf hiện Dice Game ACCEPTED ngày 30/12/2026. Vẫn cần ảnh cho báo cáo.
- Next: Người dùng gửi ảnh portfolio

### Step 0030 | C0-T03 | DONE | Deploy Sepolia

- Time: 2026-12-30T20:10:25+07:00
- Command: `yarn deploy --network sepolia --skip-prompts` in `challenge-0-tokenization`
- Result: exit 0 after 13s
- Evidence: `evidence/C0-T03-1230-201025.log`

### Step 0031 | C0-T04 | DONE | Gửi mã nguồn lên Etherscan

- Time: 2026-12-30T20:11:18+07:00
- Command: `yarn verify --network sepolia` in `challenge-0-tokenization`
- Result: exit 0 after 53s
- Evidence: `evidence/C0-T04-1230-201118.log`

### Step 0032 | C0-T04 | DONE | Kiểm tra verify qua API Etherscan

- Time: 2026-12-30T20:11:26+07:00
- Command: `python3 scripts/check_verified.py challenge-0-tokenization` in `.`
- Result: exit 0 after 8s
- Evidence: `evidence/C0-T04-1230-201126.log`

### Step 0033 | C1-T03 | DONE | Deploy Sepolia

- Time: 2026-12-30T20:12:26+07:00
- Command: `timeout 150 yarn deploy --network sepolia --skip-prompts` in `challenge-1-crowdfunding`
- Result: exit 0 after 43s
- Evidence: `evidence/C1-T03-1230-201226.log`

### Step 0034 | C1-T04 | DONE | Gửi mã nguồn lên Etherscan

- Time: 2026-12-30T20:12:43+07:00
- Command: `timeout 120 yarn verify --network sepolia` in `challenge-1-crowdfunding`
- Result: exit 0 after 17s
- Evidence: `evidence/C1-T04-1230-201243.log`

### Step 0035 | C1-T04 | DONE | Kiểm tra verify qua API Etherscan

- Time: 2026-12-30T20:12:46+07:00
- Command: `python3 scripts/check_verified.py challenge-1-crowdfunding` in `.`
- Result: exit 0 after 2s
- Evidence: `evidence/C1-T04-1230-201246.log`

### Step 0036 | C2-T03 | DONE | Deploy Sepolia

- Time: 2026-12-30T20:13:13+07:00
- Command: `timeout 150 yarn deploy --network sepolia --skip-prompts` in `challenge-2-token-vendor`
- Result: exit 0 after 46s
- Evidence: `evidence/C2-T03-1230-201313.log`

### Step 0037 | C2-T04 | DONE | Gửi mã nguồn lên Etherscan

- Time: 2026-12-30T20:13:30+07:00
- Command: `timeout 120 yarn verify --network sepolia` in `challenge-2-token-vendor`
- Result: exit 0 after 17s
- Evidence: `evidence/C2-T04-1230-201330.log`

### Step 0038 | C2-T04 | DONE | Kiểm tra verify qua API Etherscan

- Time: 2026-12-30T20:13:32+07:00
- Command: `python3 scripts/check_verified.py challenge-2-token-vendor` in `.`
- Result: exit 0 after 2s
- Evidence: `evidence/C2-T04-1230-201332.log`

### Step 0039 | C4-T03 | DONE | Deploy Sepolia

- Time: 2026-12-30T20:14:37+07:00
- Command: `timeout 150 yarn deploy --network sepolia --skip-prompts` in `challenge-4-dex`
- Result: exit 0 after 84s
- Evidence: `evidence/C4-T03-1230-201437.log`

### Step 0040 | C4-T04 | DONE | Gửi mã nguồn lên Etherscan

- Time: 2026-12-30T20:14:53+07:00
- Command: `timeout 120 yarn verify --network sepolia` in `challenge-4-dex`
- Result: exit 0 after 16s
- Evidence: `evidence/C4-T04-1230-201453.log`

### Step 0041 | C4-T04 | DONE | Kiểm tra verify qua API Etherscan

- Time: 2026-12-30T20:14:56+07:00
- Command: `python3 scripts/check_verified.py challenge-4-dex` in `.`
- Result: exit 0 after 2s
- Evidence: `evidence/C4-T04-1230-201456.log`

### Step 0042 | C5-T03 | DONE | Deploy Sepolia

- Time: 2026-12-30T20:16:14+07:00
- Command: `timeout 150 yarn deploy --network sepolia --skip-prompts` in `challenge-5-oracles`
- Result: exit 0 after 97s
- Evidence: `evidence/C5-T03-1230-201614.log`

### Step 0043 | C5-T04 | DONE | Gửi mã nguồn lên Etherscan

- Time: 2026-12-30T20:17:41+07:00
- Command: `timeout 120 yarn verify --network sepolia` in `challenge-5-oracles`
- Result: exit 0 after 86s
- Evidence: `evidence/C5-T04-1230-201741.log`

### Step 0044 | C5-T04 | DONE | Kiểm tra verify qua API Etherscan

- Time: 2026-12-30T20:17:46+07:00
- Command: `python3 scripts/check_verified.py challenge-5-oracles` in `.`
- Result: exit 0 after 5s
- Evidence: `evidence/C5-T04-1230-201746.log`

### Step 0045 | P-T03 | DONE | Ví testnet đã có tiền

- Time: 2026-12-30T20:34:02+07:00
- Summary: Người dùng chuyển 0,025 Sepolia ETH ngày 30/12/2026; sau 5 lần deploy còn khoảng 0,0178 ETH

### Step 0046 | C0-T05 | DONE | Frontend Vercel

- Time: 2026-12-30T20:34:02+07:00
- Summary: https://blockchain-challenge0-tokenization.vercel.app trả HTTP 200 ngày 30/12/2026

### Step 0047 | C1-T05 | DONE | Frontend Vercel

- Time: 2026-12-30T20:34:02+07:00
- Summary: https://blockchain-challenge1-crowdfunding.vercel.app trả HTTP 200 ngày 30/12/2026

### Step 0048 | C2-T05 | DONE | Frontend Vercel

- Time: 2026-12-30T20:34:02+07:00
- Summary: https://blockchain-challenge2-token-vendor.vercel.app trả HTTP 200 ngày 30/12/2026

### Step 0049 | C4-T05 | DONE | Frontend Vercel

- Time: 2026-12-30T20:34:02+07:00
- Summary: https://blockchain-challenge4-dex.vercel.app trả HTTP 200 ngày 30/12/2026

### Step 0050 | C5-T05 | DONE | Frontend Vercel

- Time: 2026-12-30T20:34:03+07:00
- Summary: https://blockchain-challenge5-oracles.vercel.app trả HTTP 200 ngày 30/12/2026

### Step 0051 | C2-T06 | NOTE | Trang portfolio hiện ACCEPTED

- Time: 2026-12-30T20:34:03+07:00
- Summary: Token Vendor ACCEPTED ngày 30/12/2026, chưa có ảnh

### Step 0052 | C4-T06 | NOTE | Trang portfolio hiện ACCEPTED

- Time: 2026-12-30T20:34:03+07:00
- Summary: DEX ACCEPTED ngày 30/12/2026, chưa có ảnh

### Step 0053 | C5-T06 | NOTE | Bị REJECTED, lỗi phía máy chấm

- Time: 2026-12-30T20:34:03+07:00
- Summary: Nộp cách bài DEX 1,5 giây. Máy chấm báo HH700 thiếu artifact DEX của bài 4 (0x2afb...), không chạy test Oracles nào. Khả năng cao do hai bài chấm trùng lúc
- Next: Người dùng nộp lại bài 5, từng bài một

### Step 0054 | C0-T06 | DONE | Nộp bài, có ảnh

- Time: 2026-12-30T20:44:20+07:00
- Summary: Tokenization ACCEPTED trên trang portfolio công khai ngày 30/12/2026
- Evidence: evidence/portfolio-20261230.png

### Step 0055 | C1-T06 | DONE | Nộp bài, có ảnh

- Time: 2026-12-30T20:44:21+07:00
- Summary: Crowdfunding ACCEPTED trên trang portfolio công khai ngày 30/12/2026
- Evidence: evidence/portfolio-20261230.png

### Step 0056 | C2-T06 | DONE | Nộp bài, có ảnh

- Time: 2026-12-30T20:44:21+07:00
- Summary: Token Vendor ACCEPTED trên trang portfolio công khai ngày 30/12/2026
- Evidence: evidence/portfolio-20261230.png

### Step 0057 | C3-T06 | DONE | Nộp bài, có ảnh

- Time: 2026-12-30T20:44:21+07:00
- Summary: Dice Game ACCEPTED trên trang portfolio công khai ngày 30/12/2026
- Evidence: evidence/portfolio-20261230.png

### Step 0058 | C4-T06 | DONE | Nộp bài, có ảnh

- Time: 2026-12-30T20:44:21+07:00
- Summary: Build a DEX ACCEPTED trên trang portfolio công khai ngày 30/12/2026
- Evidence: evidence/portfolio-20261230.png

### Step 0059 | C5-T06 | DONE | Nộp bài, có ảnh

- Time: 2026-12-30T20:44:21+07:00
- Summary: Oracles ACCEPTED trên trang portfolio công khai ngày 30/12/2026
- Evidence: evidence/portfolio-20261230.png

### Step 0060 | R-T01 | DONE | Báo cáo cá nhân

- Time: 2026-12-30T20:48:04+07:00
- Summary: 23120282.pdf, 4 trang: link repo, link portfolio, ảnh ACCEPTED, 14 contract, 130/130 test chính thức

### Step 0061 | R-T02 | DONE | Tải lên Drive

- Time: 2026-12-30T20:48:04+07:00
- Summary: 23120282.pdf đã nằm trong thư mục Lab03-Report-Individual

### Step 0062 | P-T02 | NOTE | Repo chuyển sang public

- Time: 2026-12-30T20:48:04+07:00
- Summary: Đã quét toàn bộ lịch sử, không có khóa bí mật; mở được khi không đăng nhập
