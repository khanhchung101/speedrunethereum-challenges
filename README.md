# SpeedRunEthereum, Challenge 0 đến 5

Bài thực hành Lab 3, môn Blockchain và ứng dụng. MSSV 23120282.

| Challenge | Contract chính | Test chính thức |
|---|---|---|
| [0. Tokenization](challenge-0-tokenization) | `YourCollectible` | 3 |
| [1. Crowdfunding](challenge-1-crowdfunding) | `CrowdFund` | 13 (thêm 2 test riêng) |
| [2. Token Vendor](challenge-2-token-vendor) | `Vendor`, `YourToken` | 13 |
| [3. Dice Game](challenge-3-dice-game) | `RiggedRoll` | 8 |
| [4. DEX](challenge-4-dex) | `DEX` | 12 |
| [5. Oracles](challenge-5-oracles) | `WhitelistOracle`, `StakingOracle`, `OptimisticOracle` | 81 |

## Chạy lại

Cần Node 22 trở lên. Trong thư mục của từng challenge:

```
yarn install
yarn test
yarn chain     # terminal 1
yarn deploy    # terminal 2
yarn start     # terminal 3, đổi targetNetworks sang chains.hardhat nếu dùng chain local
```

Nhật ký thực hiện nằm trong [PLAN.md](PLAN.md), log gốc trong [evidence](evidence).
