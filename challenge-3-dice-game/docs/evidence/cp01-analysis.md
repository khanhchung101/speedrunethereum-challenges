# CP01 — Phân tích DiceGame.sol (chỉ đọc, không sửa)

## Thuật toán sinh số (DiceGame.sol:48-50)

```solidity
bytes32 prevHash = blockhash(block.number - 1);
bytes32 hash = keccak256(abi.encodePacked(prevHash, address(this), nonce));
uint256 roll = uint256(hash) % 16;
```

- Đầu vào: `blockhash(block.number - 1)` (hash khối trước, công khai),
  `address(this)` (địa chỉ DiceGame, công khai), `nonce` (public, tăng mỗi lần roll).
- Đầu ra: `roll` trong 0–15.
- Điều kiện thắng (dòng 59): `if (roll > 5) return;` → thắng khi roll ∈ {0,1,2,3,4,5}
  (6/16 = 37.5% cơ hội).
- Phí mỗi lần roll: đúng 0.002 ETH (dòng 44, `NotEnoughEther` nếu thiếu).
- Giải thưởng: 40% phí roll cộng vào `prize`; khi thắng, toàn bộ `prize` gửi cho
  `msg.sender`, rồi `prize` reset = 10% số dư hợp đồng.

## Vì sao khai thác được

Mọi đầu vào của keccak đều đã biết **trước khi giao dịch thực thi** và không đổi
trong cùng một transaction: cùng `block.number` ⇒ cùng `blockhash(block.number-1)`,
cùng địa chỉ DiceGame, cùng `nonce` (public qua `diceGame.nonce()`).
Hợp đồng tấn công `RiggedRoll` tính đúng phép hash đó, chỉ gọi
`rollTheDice{value: 0.002 ether}()` khi kết quả dự đoán ≤ 5, ngược lại revert với
`NotWinningRoll`. Lúc này `msg.sender` trong DiceGame chính là địa chỉ RiggedRoll,
nên khi sao chép hash phải dùng `address(diceGame)`, không phải `address(this)`.

## Mô hình rủi ro và gas

- Randomness dạng này là giả ngẫu nhiên dự đoán được (predictable), không an toàn
  cho tiền/tài sản thật. Sản phẩm thực tế cần commit-reveal hoặc VRF (Chainlink VRF).
- Lần gọi `riggedRoll()` dự đoán thua vẫn revert nhưng **vẫn tốn gas** — không có
  chuyện thử miễn phí.
- Phạm vi bài này: chỉ khai thác hợp đồng DiceGame giáo dục ở môi trường local/testnet
  được phép; không tấn công hợp đồng lạ, không dùng mainnet.
