# GHOP GHOP (GHP)

GHOP GHOP is an experimental independent proof-of-work blockchain derived from Bitcoin Core.

> **Status: development / test only.** This repository is not a production-ready network. Do not use real funds or treat any coins as having value. The network has no independent DNS seed operators, no public mining infrastructure, and has not completed a security or consensus review.

## Consensus profile

| Parameter | GHOP setting |
|---|---:|
| Name | GHOP GHOP |
| Ticker | GHP (provisional; ticker uniqueness not guaranteed) |
| Proof of work | SHA-256d |
| Ledger model | UTXO |
| Initial block subsidy | 50 GHP |
| Halving interval | 210,000 blocks |
| Target block spacing | 600 seconds |
| Decimal precision | 8 |
| Intended maximum supply | 21,000,000 GHP |
| Mainnet P2P port | 19444 |
| Mainnet RPC port | 19443 |
| Bech32 address prefix | `ghp` |
| Development testnet P2P port | 19445 |
| Development testnet RPC port | 19446 |
| Development testnet Bech32 prefix | `tghp` |

With a 50 GHP subsidy halving every 210,000 blocks and integer base-unit rounding, the scheduled subsidy issuance is **20,999,999.9769 GHP**, slightly below the 21 million ceiling. Transaction fees are transfers between users and are not new issuance.

## Current implementation status

- Bitcoin Core source snapshot imported from upstream commit `75d50cb2ccbd501881a88bf527fcb6dc0a050877`.
- GHOP main-network message magic, ports, data directory, address prefixes, and genesis block configured in the source.
- Main-network DNS seeds and fixed seeds are intentionally empty until GHOP-operated infrastructure exists.
- Bitcoin-specific assume-valid, assume-UTXO, chain-work, and transaction-rate assumptions are cleared for GHOP.
- A build workflow compiles `bitcoind`, `bitcoin-cli`, and `test_bitcoin`; runs validation tests including GHOP-specific parameter and money-range checks; verifies mainnet/testnet genesis initialization and wallet address prefixes; and starts two isolated testnet nodes to check peer connectivity. CI must pass on the latest commit before this branch is considered build-verified.

The import is a **source snapshot**, not a Git-history-preserving fork. Bitcoin Core's upstream history is not included in this branch.

## Build

This source currently retains Bitcoin Core's build system and executable names.

On Ubuntu, install the build dependencies:

```sh
sudo apt-get update
sudo apt-get install -y build-essential cmake pkg-config python3 libevent-dev libboost-dev libsqlite3-dev
```

Configure and build the node and command-line client:

```sh
cmake -S . -B build -DBUILD_GUI=OFF -DBUILD_TESTS=OFF -DBUILD_BENCH=OFF -DWITH_ZMQ=OFF
cmake --build build --target bitcoind bitcoin-cli -j2
```

The GHOP main network currently uses the `main` chain selector in this development build:

```sh
./build/bin/bitcoind -chain=main
```

Do not expose RPC to the public internet. Use a local development machine and test-only data.

## GHOP development testnet

The development test network is selected with Bitcoin Core's `-testnet4` selector, but it has GHOP-specific consensus identity and genesis parameters. It uses P2P port `19445`, RPC port `19446`, the `ghop-testnet` data directory, message magic `GHPT`, and Bech32 prefix `tghp`. It has no DNS or fixed seed nodes yet, so two nodes must be connected manually until GHOP seed infrastructure is operated. Its low proof-of-work target is for local development only; it is not a secure public mining network.

Start it only with disposable test data:

```sh
./build/bin/bitcoind -testnet4
```

Never reuse mainnet data directories for testnet, or vice versa.

## Important remaining work

Before any public testnet or mainnet:
1. Finish and independently verify all consensus parameters and genesis serialization.
2. Add GHOP-specific unit and functional tests, including subsidy, halving boundaries, maximum issuance, reorgs, difficulty adjustment, and transaction validation.
3. Rename binaries, config files, data paths, UI strings, and documentation consistently.
4. Set up independent DNS/fixed seed infrastructure and peer discovery.
5. Run reproducible builds, fuzzing, security review, and multi-node interoperability tests.
6. Publish a testnet only after the above checks pass.

## License and attribution

This project is derived from Bitcoin Core. Retain the upstream `COPYING` file and all applicable copyright and license notices. See `COPYING` for the MIT license.
