import unittest

from bot import ema, rsi


class SignalMathTests(unittest.TestCase):
    def test_ema_tracks_series(self):
        values = [1, 2, 3, 4]
        result = ema(values, 3)
        self.assertEqual(len(result), len(values))
        self.assertAlmostEqual(result[-1], 3.125, places=3)

    def test_rsi_is_bounded_and_overbought(self):
        values = [float(value) for value in range(1, 31)]
        self.assertEqual(rsi(values), 100.0)

    def test_rsi_needs_enough_values(self):
        self.assertIsNone(rsi([1, 2, 3]))


if __name__ == "__main__":
    unittest.main()
