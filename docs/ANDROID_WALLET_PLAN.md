# GHOP Android wallet plan

## Goal

Create an Android application for the GHOP network with receive-address display, QR sharing, balance and transaction history, send flow, and encrypted local wallet backup.

## Existing foundation

The repository is based on Bitcoin Core and contains its desktop/server wallet implementation under `src/wallet`. The repository tree currently has no Android application module. A desktop wallet is not an Android APK, and an Android app cannot safely be described as ready until it has been built, installed, and tested on real devices.

## Proposed architecture

- Android client: native Kotlin application.
- Key custody: private keys generated and retained on the device; never sent to a server, chat, analytics, or source control.
- Network access: a documented, authenticated interface to a GHOP node or a separately reviewed light-client service.
- Address handling: GHOP mainnet and testnet prefixes must be distinct and validated.
- Transactions: construct, sign, validate, and broadcast only after the node interface and transaction behavior are tested on testnet.
- Backup: encrypted export with clear recovery instructions; no cloud upload by default.
- Build: reproducible APK/AAB build, dependency pinning, and signed release artifacts.

## Release gates

1. Confirm GHOP node compilation and consensus tests pass.
2. Complete testnet peer infrastructure and stable node RPC/interface documentation.
3. Implement address parsing and QR tests against GHOP test vectors.
4. Implement testnet-only wallet creation, backup, restore, receive, and send.
5. Verify transaction signing and broadcast against multiple independent testnet nodes.
6. Run Android security review and test on supported Android versions.
7. Only after independent review, consider a mainnet-capable release.

## Security rules

- Never ask users to paste seed phrases or private keys into support chats.
- Never commit wallet files, seed phrases, private keys, or signing secrets to GitHub.
- Do not use a production wallet for early testnet development.
- Clearly label testnet coins as having no monetary value.
- Do not call the app production-ready until the release gates are complete.
