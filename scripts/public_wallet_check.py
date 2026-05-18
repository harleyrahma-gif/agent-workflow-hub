#!/usr/bin/env python3
"""Public wallet balance checker example.

This script intentionally uses only a public wallet address. It does not need
private keys and cannot sign transactions.
"""
import json
import sys
import urllib.request

RPC = "https://1rpc.io/eth"


def rpc_call(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def main():
    if len(sys.argv) != 2:
        print("Usage: public_wallet_check.py 0xAddress")
        return 2
    address = sys.argv[1]
    if not address.startswith("0x") or len(address) != 42:
        print("Invalid EVM address")
        return 2
    result = rpc_call("eth_getBalance", [address, "latest"])
    wei = int(result.get("result", "0x0"), 16)
    eth = wei / 10**18
    print(json.dumps({"address": address, "eth_balance": eth}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
