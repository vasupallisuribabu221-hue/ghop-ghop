# GHOP mining and network readiness

## Current implementation status

The Bitcoin Core-derived source tree includes the node's proof-of-work validation and mining interfaces. The GHOP mainnet parameters currently specify SHA-256d, a 600-second target spacing, a 210,000-block halving interval, and a 50 GHP initial subsidy. The repository also contains a low-difficulty testnet configuration.

This is not evidence that a public mining pool, public seed nodes, or a production mining service exists.

## Safe development sequence

1. Build the node and run the complete unit and functional test suites.
2. Start isolated GHOP testnet nodes and verify that they agree on the same genesis block and chain.
3. Exercise block-template and block-submission interfaces on testnet only.
4. Test difficulty retargeting, invalid proof-of-work rejection, coinbase maturity, subsidy boundaries, and reorganization handling.
5. Run two or more independently configured nodes and verify peer discovery and propagation.
6. Obtain an independent consensus and security review before any mainnet launch.

## Monetary policy consistency

The consensus code currently uses a 50 GHP initial subsidy and 210,000-block halvings. The amount range is 21,000,000 GHP. The test suite records scheduled issuance of 20,999,999.9769 GHP under integer base-unit halving. Keep the whitepaper, JSON parameters, tests, and actual consensus implementation synchronized. Do not change monetary policy after launch without an explicit consensus migration plan.

## Not yet available

- Public DNS seeds or maintained fixed seed nodes
- A public mining pool or hosted mining service
- Independent security/consensus audit
- Production launch approval

All mining experiments in this development phase should remain on the isolated testnet. Do not direct users to send funds or expose a wallet to an unreviewed public network.
