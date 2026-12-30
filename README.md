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

## Bản triển khai trên Sepolia

Cả 6 challenge đã ACCEPTED trên [trang portfolio](https://speedrunethereum.com/builders/0x9EFf5aFeeD5B64653C0d2ec94016E94b5e6d00bf) ([ảnh chụp ngày 30/12/2026](evidence/portfolio-20261230.png)). Mã nguồn các contract đã verify trên Etherscan.

| Challenge | Ứng dụng | Contract |
|---|---|---|
| 0. Tokenization | [web](https://blockchain-challenge0-tokenization.vercel.app) | [`YourCollectible`](https://sepolia.etherscan.io/address/0xa92973264306e0e68fbe156cd31cd0399f42322a) |
| 1. Crowdfunding | [web](https://blockchain-challenge1-crowdfunding.vercel.app) | [`CrowdFund`](https://sepolia.etherscan.io/address/0x33fa4dfa10ff39fa40eb23743e027aae35476b71), [`FundingRecipient`](https://sepolia.etherscan.io/address/0xfd1d42e861112540eabccd724403b663e9671910) |
| 2. Token Vendor | [web](https://blockchain-challenge2-token-vendor.vercel.app) | [`Vendor`](https://sepolia.etherscan.io/address/0x011947bcb52ab18bfb0252c72aac443945c0f6b3), [`YourToken`](https://sepolia.etherscan.io/address/0xb3fe526ad503f1af44ab4800f908629fa58a8e54) |
| 3. Dice Game | [web](https://blockchain-challenge3-dice-game.vercel.app) | [`RiggedRoll`](https://sepolia.etherscan.io/address/0x3dae356a7437589d92b6f96613ceeba613591cd8), [`DiceGame`](https://sepolia.etherscan.io/address/0xb7f699320bf49e6329857d9d16b9e0a5436e394f) |
| 4. DEX | [web](https://blockchain-challenge4-dex.vercel.app) | [`DEX`](https://sepolia.etherscan.io/address/0x2afbb2cb55198e19200efbf36cca56f902b59c5f), [`Balloons`](https://sepolia.etherscan.io/address/0xa7b13a0faf58946cd50928ffdfc6f1f06c8a3b46) |
| 5. Oracles | [web](https://blockchain-challenge5-oracles.vercel.app) | [`WhitelistOracle`](https://sepolia.etherscan.io/address/0x6064ae07a479616033d61acdbb1d376d498fd6f8), [`StakingOracle`](https://sepolia.etherscan.io/address/0xe69c676b1accf4f7b70038fab27ad5e52ca745b0), [`ORA`](https://sepolia.etherscan.io/address/0x9b2e38023e67b56d0692a7cf4b373e9e918de20e), [`OptimisticOracle`](https://sepolia.etherscan.io/address/0x12bdad07122a74a5672b2cc18a2ef51d7b776d8b), [`Decider`](https://sepolia.etherscan.io/address/0x2b473c797bdfe42388ead4618f0d5f68486c2825) |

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
