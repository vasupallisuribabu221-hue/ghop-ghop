"""GHOP GHOP block subsidy schedule.

All amounts are integer base units (1 GHP = 100,000,000 base units).
This module is a policy calculator, not a consensus implementation.
"""

COIN = 100_000_000
MAX_MONEY = 21_000_000 * COIN
INITIAL_SUBSIDY = 50 * COIN
HALVING_INTERVAL = 210_000


def block_subsidy(height: int) -> int:
    """Return the subsidy for a block height."""
    if height < 0:
        raise ValueError("height must be non-negative")
    halvings = height // HALVING_INTERVAL
    if halvings >= 64:
        return 0
    return min(INITIAL_SUBSIDY >> halvings, MAX_MONEY)


def scheduled_issuance() -> int:
    """Sum the theoretical subsidy over all eras, in base units."""
    total = 0
    for halvings in range(64):
        reward = INITIAL_SUBSIDY >> halvings
        if reward == 0:
            break
        total += reward * HALVING_INTERVAL
    return min(total, MAX_MONEY)


if __name__ == "__main__":
    total = scheduled_issuance()
    print(f"Scheduled issuance: {total / COIN:.8f} GHP")
    print(f"Hard cap: {MAX_MONEY / COIN:.8f} GHP")
