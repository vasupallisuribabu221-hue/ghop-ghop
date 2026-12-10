# GHOP GHOP (GHP)

GHOP GHOP is an experimental independent SHA-256d proof-of-work blockchain project based on Bitcoin Core.

## Development branches

- `main`: project overview, consensus policy calculator, and Python policy tests.
- `bitcoin-upstream`: Bitcoin Core source snapshot with GHOP mainnet and development-testnet parameters plus CI startup checks.

The upstream snapshot is based on Bitcoin Core commit `75d50cb2ccbd501881a88bf527fcb6dc0a050877`. Its Git history is not included; source and upstream license notices are retained.

## Monetary policy

- Maximum supply ceiling: 21,000,000 GHP
- Initial block subsidy: 50 GHP
- Halving interval: 210,000 blocks
- Target block spacing: 600 seconds
- Decimal precision: 8
- Proof of work: SHA-256d
- Ledger: UTXO
- Fees: Bitcoin-style transaction fees; fees are transfers, not new issuance

The scheduled subsidy issuance under this integer-base-unit schedule is 20,999,999.9769 GHP. This is below the 21 million ceiling because each subsidy is rounded down to whole base units. The C++ `MAX_MONEY` constant is a per-value consensus range check; the issuance schedule and consensus validation still require comprehensive review.

## Networks

### Mainnet configuration (not launched)

- P2P / RPC ports: 19444 / 19443
- Bech32 HRP: `ghp`
- P2PKH / P2SH / WIF prefixes: 38 / 50 / 166
- Genesis hash: `0000c83644f951aa511c2d0c2545584d6a24e9c0b8db177b2166b7c9f1d0369d`

### Development testnet configuration

- Start with Bitcoin Core's `-testnet4` selector in the GHOP source build.
- Data directory: `ghop-testnet`
- P2P / RPC ports: 19445 / 19446
- Bech32 HRP: `tghp`
- P2PKH / P2SH / WIF prefixes: 39 / 51 / 167
- Separate GHOP testnet genesis hash: `53260130a69890f6f54d4eae4e72abc42746861b7dba3ef90a1c1d5eb26afa44`
- Low difficulty is intentional for development. No public seed nodes are configured.

## Status

**Experimental development only — not safe for real funds or public mainnet use.** Mainnet and testnet chain parameters are configured in source. CI is set up to compile the node/CLI/test binary, run GHOP consensus and subsidy tests, check both genesis identities, create and validate network-specific wallet addresses, and verify two-node testnet peer connectivity. The latest CI run is queued; a green build is not yet confirmed.

Still required: broader consensus boundary and reorganization tests, multi-node transaction synchronization tests, independent seed-node infrastructure, mining integration, reproducible release builds, and an external security audit. Wallet/address and basic two-node peer checks are now included in CI but remain unverified until the latest run passes.

No public network has been deployed and no spendable GHP has been mined. The genesis coinbase output is unspendable by design.

See the [source branch](https://github.com/vasupallisuribabu221-hue/ghop-ghop/tree/bitcoin-upstream) and [Actions](https://github.com/vasupallisuribabu221-hue/ghop-ghop/actions) for implementation and CI status.

Bitcoin Core is distributed under the MIT license. Preserve the `COPYING` file and all applicable notices.
