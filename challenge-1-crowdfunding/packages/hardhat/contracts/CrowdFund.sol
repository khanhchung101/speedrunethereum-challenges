// SPDX-License-Identifier: MIT
pragma solidity 0.8.20; // Do not change the solidity version as it negatively impacts submission grading

import "hardhat/console.sol";
import "./FundingRecipient.sol";

contract CrowdFund {
    /////////////////
    /// Errors //////
    /////////////////

    error NotOpenToWithdraw();
    error WithdrawTransferFailed(address to, uint256 amount);
    error TooEarly(uint256 deadline, uint256 currentTimestamp);
    error AlreadyCompleted();
    error ContributionPeriodOver(uint256 deadline, uint256 currentTimestamp);

    //////////////////////
    /// State Variables //
    //////////////////////

    FundingRecipient public fundingRecipient;
    mapping(address => uint256) public balances;
    bool public openToWithdraw;
    uint256 public deadline = block.timestamp + 2 hours;
    uint256 public constant threshold = 1 ether;

    ////////////////
    /// Events /////
    ////////////////

    // Unnamed parameters: the frontend reads them by index.
    event Contribution(address, uint256);

    ///////////////////
    /// Modifiers /////
    ///////////////////

    modifier notCompleted() {
        if (fundingRecipient.completed()) revert AlreadyCompleted();
        _;
    }

    ///////////////////
    /// Constructor ///
    ///////////////////

    constructor(address fundingRecipientAddress) {
        fundingRecipient = FundingRecipient(fundingRecipientAddress);
    }

    ///////////////////
    /// Functions /////
    ///////////////////

    /// @dev Closed after the deadline. Otherwise a late contribution could lift a failed round over the
    ///      threshold and let a second execute() send away ETH that contributors were due to get back.
    function contribute() public payable notCompleted {
        if (block.timestamp > deadline) revert ContributionPeriodOver(deadline, block.timestamp);
        balances[msg.sender] += msg.value;
        emit Contribution(msg.sender, msg.value);
    }

    function withdraw() public notCompleted {
        if (!openToWithdraw) revert NotOpenToWithdraw();

        uint256 amount = balances[msg.sender];
        balances[msg.sender] = 0; // effect before interaction: blocks re-entrancy

        (bool success, ) = msg.sender.call{ value: amount }("");
        if (!success) revert WithdrawTransferFailed(msg.sender, amount);
    }

    function execute() public notCompleted {
        if (block.timestamp <= deadline) revert TooEarly(deadline, block.timestamp);

        if (address(this).balance >= threshold) {
            fundingRecipient.complete{ value: address(this).balance }();
        } else {
            openToWithdraw = true;
        }
    }

    receive() external payable {
        contribute();
    }

    ////////////////////////
    /// View Functions /////
    ////////////////////////

    function timeLeft() public view returns (uint256) {
        return deadline > block.timestamp ? deadline - block.timestamp : 0;
    }
}
