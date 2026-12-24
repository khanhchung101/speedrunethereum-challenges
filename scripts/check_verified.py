"""Ask the Etherscan API whether every Sepolia contract of a challenge has verified source. Exit 1 if not."""
import json, os, sys, time, urllib.request
from pathlib import Path

folder = Path(sys.argv[1]) / "packages/hardhat/deployments/sepolia"
key, failed = os.environ["ETHERSCAN_API_KEY"], False
files = sorted(p for p in folder.glob("*.json") if "address" in json.loads(p.read_text()))
if not files:
    sys.exit(f"No deployment files in {folder}")
for path in files:
    address = json.loads(path.read_text())["address"]
    url = f"https://api.etherscan.io/v2/api?chainid=11155111&module=contract&action=getsourcecode&address={address}&apikey={key}"
    name = ""
    for _ in range(4):
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        result = json.load(urllib.request.urlopen(request, timeout=20))["result"]
        name = result[0].get("ContractName", "") if isinstance(result, list) else ""
        if name:
            break
        time.sleep(3)
    print(f"{path.stem:22} {address} {'verified as ' + name if name else 'NOT VERIFIED'}")
    failed |= not name
sys.exit(1 if failed else 0)
