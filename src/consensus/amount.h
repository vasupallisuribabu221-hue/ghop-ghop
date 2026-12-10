// Copyright (c) 2009-2010 Satoshi Nakamoto
// Copyright (c) 2009-present The Bitcoin Core developers
// Distributed under the MIT software license, see the accompanying
// file COPYING or http://www.opensource.org/licenses/mit-license.php.

#ifndef BITCOIN_CONSENSUS_AMOUNT_H
#define BITCOIN_CONSENSUS_AMOUNT_H

#include <cstdint>

/** Amount in GHOP base units (Can be negative). */
typedef int64_t CAmount;

/** The amount of base units in one GHP. */
inline constexpr CAmount COIN{100'000'000};

/** No individual amount larger than this (in base units) is valid.
 *
 * This is a per-value range check, not a cumulative supply counter. GHOP's
 * scheduled issuance is controlled by the block subsidy rules. As this check
 * is used by consensus-critical validation code, changing it can cause a fork.
 */
inline constexpr CAmount MAX_MONEY{21'000'000 * COIN};
inline bool MoneyRange(const CAmount& nValue) { return (nValue >= 0 && nValue <= MAX_MONEY); }

#endif // BITCOIN_CONSENSUS_AMOUNT_H
