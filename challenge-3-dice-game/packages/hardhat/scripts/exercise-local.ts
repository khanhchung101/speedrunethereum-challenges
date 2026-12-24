import { network } from "hardhat";

/**
 * Local end-to-end exercise (CP00-T03 / CP01-T02 / CP02-T03):
 * deploy DiceGame, fund prize pool, deploy RiggedRoll, fund it from the
 * local deployer account, take one honest baseline roll, show one losing
 * riggedRoll reverting ON-CHAIN (receipt status 0, gas still spent), then
 * wait for a winning prediction and land it, and finally withdraw.
 * Run: npx tsx scripts/exercise-local.ts (from packages/hardhat)
 */
async function main() {
  const { ethers } = await network.create();
  const [deployer] = await ethers.getSigners();
  console.log("Deployer:", deployer.address);
  const rollAmount = ethers.parseEther("0.002");

  const DiceGame = await ethers.getContractFactory("DiceGame");
  const diceGame = await DiceGame.deploy();
  await diceGame.waitForDeployment();
  const diceGameAddress = await diceGame.getAddress();
  console.log("DiceGame:", diceGameAddress);

  // NOTE: plain funding does not raise `prize` (only rolls add 40% of the fee);
  // the constructor ran on an empty balance, so prize starts at 0 by design.
  await (await deployer.sendTransaction({ to: diceGameAddress, value: ethers.parseEther("0.05") })).wait();
  console.log("DiceGame funded with 0.05 ETH, prize:", ethers.formatEther(await diceGame.prize()));

  const RiggedRoll = await ethers.getContractFactory("contracts/RiggedRoll.sol:RiggedRoll");
  const riggedRoll = await RiggedRoll.deploy(diceGameAddress);
  await riggedRoll.waitForDeployment();
  const riggedRollAddress = await riggedRoll.getAddress();
  console.log("RiggedRoll:", riggedRollAddress);

  await (await deployer.sendTransaction({ to: riggedRollAddress, value: ethers.parseEther("0.01") })).wait();
  console.log("RiggedRoll funded from local deployer account");

  // Baseline: one honest direct roll (win or loss sample).
  const nonceBefore = await diceGame.nonce();
  await (await diceGame.rollTheDice({ value: rollAmount })).wait();
  console.log(`Baseline direct roll sent (nonce ${nonceBefore} -> ${await diceGame.nonce()})`);

  async function predict(): Promise<bigint> {
    const latest = await ethers.provider.getBlock("latest");
    const nonce = await diceGame.nonce();
    const hash = ethers.solidityPackedKeccak256(
      ["bytes32", "address", "uint256"],
      [latest!.hash, diceGameAddress, nonce],
    );
    return BigInt(hash) % 16n;
  }

  // Advance one block until the prediction is a LOSING roll, then send a real
  // losing riggedRoll with explicit gas (skips estimation) to prove the
  // on-chain revert still consumes gas.
  let predicted = await predict();
  let guard = 0;
  while (predicted <= 5n && guard < 40) {
    await (await deployer.sendTransaction({ to: deployer.address, value: 0n })).wait();
    predicted = await predict();
    guard += 1;
  }
  console.log("Losing prediction found:", predicted.toString());
  // NOTE (observed): Hardhat EDR rejects the reverting send at broadcast time
  // (no status-0 receipt is produced locally). On a live network the same tx
  // would be mined with status 0 and still consume gas up to the revert.
  try {
    const losingTx = await riggedRoll.riggedRoll({ gasLimit: 200000n });
    const losingReceipt = await losingTx.wait();
    console.log(`Losing riggedRoll mined: status=${losingReceipt!.status} gasUsed=${losingReceipt!.gasUsed}`);
  } catch (error: any) {
    console.log(`Losing riggedRoll rejected as expected at send time. Return data: ${error?.data}`);
  }

  // Advance blocks until the prediction is WINNING, then land it.
  predicted = await predict();
  guard = 0;
  while (predicted > 5n && guard < 60) {
    await (await deployer.sendTransaction({ to: deployer.address, value: 0n })).wait();
    predicted = await predict();
    guard += 1;
  }
  console.log("Winning prediction found:", predicted.toString());
  const winTx = await riggedRoll.riggedRoll();
  const winReceipt = await winTx.wait();
  console.log(`Winning riggedRoll mined after nonce ${await diceGame.nonce()}, gasUsed=${winReceipt!.gasUsed}`);

  const balance = await ethers.provider.getBalance(riggedRollAddress);
  console.log("RiggedRoll balance before withdraw:", ethers.formatEther(balance));
  await (await riggedRoll.withdraw(deployer.address, balance)).wait();
  const after = await ethers.provider.getBalance(riggedRollAddress);
  console.log("Withdraw OK, RiggedRoll balance after:", ethers.formatEther(after));
}

main().catch(error => {
  console.error(error);
  process.exit(1);
});
