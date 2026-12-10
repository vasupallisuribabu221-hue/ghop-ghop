# GHOP GHOP (GHP)

GHOP GHOP is an experimental Bitcoin-inspired blockchain project. This repository currently contains a consensus-parameter draft and a tested block-subsidy calculator. It is **not** a complete node, wallet, miner, or launch-ready cryptocurrency.

## Proposed consensus parameters

- Maximum monetary supply: 21,000,000 GHP
- Initial block subsidy: 50 GHP
- Halving interval: 210,000 blocks
- Target block interval: 600 seconds
- Monetary precision: 8 decimal places (1 GHP = 100,000,000 base units)
- Proof of work: Bitcoin-style double SHA-256 (SHA-256d)
- Ledger model intended: Bitcoin-style UTXO
- Transaction fees: paid to block producers; fees are transfers, not new issuance

## Important issuance detail

With a 50 GHP initial subsidy and a 210,000-block halving interval, integer base-unit rounding produces scheduled issuance of **20,999,999.9769 GHP**, below the 21 million cap. This is a schedule calculation only; a production consensus implementation must also validate cumulative money creation across all blocks.

## Current status

This is a starter scaffold only. Before any public testnet or mainnet, the project still needs a full node implementation or carefully maintained Bitcoin Core fork, genesis block and chain parameters, network identifiers and ports, address prefixes, difficulty adjustment review, checkpoints/bootstrap strategy, wallet integration, mining support, integration tests, security review, and reproducible builds.

Do not use real funds or advertise this as production-ready.
