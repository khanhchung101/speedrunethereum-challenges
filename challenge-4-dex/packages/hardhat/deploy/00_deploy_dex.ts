import { parseEther } from "viem";
import { artifacts, deployScript } from "../rocketh/deploy.js";

/**
 * Deploys "Balloons" and "DEX".
 *
 * On localhost, the deployer is a test account that is already funded.
 *
 * To deploy to a live network (e.g. `yarn deploy --network sepolia`), create a deployer account
 * with `yarn generate`, fund it, and check its balance with `yarn account`.
 */
export default deployScript(
  async ({ deploy, execute, name, namedAccounts }) => {
    const { deployer } = namedAccounts;

    const balloons = await deploy("Balloons", {
      account: deployer,
      artifact: artifacts.Balloons,
      args: [],
    });

    const dex = await deploy("DEX", {
      account: deployer,
      artifact: artifacts.DEX,
      args: [balloons.address],
    });

    // Optional: send 10 BAL to the wallet used in the UI, e.g. FRONTEND_ADDRESS=0x... yarn deploy
    const frontendAddress = process.env.FRONTEND_ADDRESS as `0x${string}` | undefined;
    if (frontendAddress) {
      await execute(balloons, {
        functionName: "transfer",
        args: [frontendAddress, parseEther("10")],
        account: deployer,
      });
    }

    // 5 ETH locally; a small pool on live testnets, where ETH comes from a faucet.
    const isLocal = name === "default" || name === "localhost" || name === "hardhat";
    const seed = parseEther(isLocal ? "5" : "0.005");
    await execute(balloons, { functionName: "approve", args: [dex.address, parseEther("100")], account: deployer });
    await execute(dex, { functionName: "init", args: [seed], value: seed, account: deployer });
  },
  // Tags are useful if you have multiple deploy files and only want to run one of them.
  // e.g. yarn deploy --tags DEX
  { tags: ["Balloons", "DEX"] },
);
