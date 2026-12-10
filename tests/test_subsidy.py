import unittest

from consensus.subsidy import (
    COIN, MAX_MONEY, HALVING_INTERVAL, block_subsidy, scheduled_issuance
)


class SubsidyTests(unittest.TestCase):
    def test_initial_subsidy(self):
        self.assertEqual(block_subsidy(0), 50 * COIN)

    def test_halving_boundary(self):
        self.assertEqual(block_subsidy(HALVING_INTERVAL - 1), 50 * COIN)
        self.assertEqual(block_subsidy(HALVING_INTERVAL), 25 * COIN)

    def test_second_halving(self):
        self.assertEqual(block_subsidy(2 * HALVING_INTERVAL), 12_50000000)

    def test_negative_height_rejected(self):
        with self.assertRaises(ValueError):
            block_subsidy(-1)

    def test_issuance_below_cap(self):
        self.assertEqual(scheduled_issuance(), 2_099_999_997_690_000)
        self.assertLessEqual(scheduled_issuance(), MAX_MONEY)

    def test_precision(self):
        self.assertEqual(COIN, 100_000_000)


if __name__ == "__main__":
    unittest.main()
