# GHOP GHOP (GHP)

GHOP GHOP is an experimental independent SHA-256d proof-of-work blockchain project based on Bitcoin Core.

## Development branches

- `main`: project setup, consensus policy calculator, and automation.
- `bitcoin-upstream`: imported Bitcoin Core source snapshot with initial GHOP main-network parameters and a build workflow.

The upstream snapshot is based on Bitcoin Core commit `75d50cb2ccbd501881a88bf527fcb6dc0a050877`. Its Git history is not included; source and upstream license notices are retained.

## Current design

- Maximum supply ceiling: 21,000,000 GHP
- Initial subsidy: 50 GHP
- Halving interval: 210,000 blocks
- Target block spacing: 600 seconds
- Decimal precision: 8
- Proof of work: SHA-256d
- Ledger: UTXO
- Mainnet P2P/RPC ports: 19444 / 19443
- Bech32 HRP: `ghp`

The scheduled subsidy issuance under these parameters is 20,999,999.9769 GHP, below the 21 million ceiling because rewards are rounded down to integer base units.

## Status

**Development only — not safe for real funds or public mainnet use.** The imported source branch is undergoing configuration and build validation. It does not yet constitute a finished, audited, production-ready blockchain. GHOP-operated seed nodes, multi-node tests, consensus review, wallet branding, and security review remain outstanding.

See the [development branch](https://github.com/vasupallisuribabu221-hue/ghop-ghop/tree/bitcoin-upstream) for the active source tree and [Actions](https://github.com/vasupallisuribabu221-hue/ghop-ghop/actions) for build results.

Bitcoin Core is distributed under the MIT license. Preserve the `COPYING` file and all applicable notices.
