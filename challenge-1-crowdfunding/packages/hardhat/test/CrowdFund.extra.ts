// Extra tests for the late-contribution guard. The official tests in CrowdFund.ts are unchanged.
import { network } from "hardhat";
import { expect } from "chai";

describe("CrowdFund extra: failed round stays refundable", function () {
  async function failedRound() {
    const { ethers, networkHelpers } = await network.create();
    const [, alice, bob] = await ethers.getSigners();
    const recipient = await (await ethers.getContractFactory("FundingRecipient")).deploy();
    const crowdFund = (await (
      await ethers.getContractFactory("CrowdFund")
    ).deploy(await recipient.getAddress())) as any;
    await crowdFund.connect(alice).contribute({ value: ethers.parseEther("0.4") });
    await networkHelpers.time.increase(3 * 3600);
    await crowdFund.execute();
    return { ethers, recipient: recipient as any, crowdFund, alice, bob };
  }

  it("rejects contributions after the deadline, by function call and by plain transfer", async function () {
    const { ethers, crowdFund, bob } = await failedRound();
    const value = ethers.parseEther("1");
    await expect(crowdFund.connect(bob).contribute({ value })).to.be.revertedWithCustomError(
      crowdFund,
      "ContributionPeriodOver",
    );
    await expect(bob.sendTransaction({ to: await crowdFund.getAddress(), value })).to.be.revertedWithCustomError(
      crowdFund,
      "ContributionPeriodOver",
    );
  });

  it("keeps the refund available even if execute() is called again", async function () {
    const { ethers, recipient, crowdFund, alice } = await failedRound();
    await crowdFund.execute();
    expect(await recipient.completed()).to.equal(false);
    await expect(crowdFund.connect(alice).withdraw()).to.changeEtherBalance(ethers, alice, ethers.parseEther("0.4"));
  });
});
