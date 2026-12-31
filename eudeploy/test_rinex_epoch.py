import unittest
from datetime import datetime
from eudeploy.rinex_epoch import parse_epoch_line, gps_time, seconds_of_week, epoch_gaps


class TestRinexEpoch(unittest.TestCase):
    def test_parse_line(self):
        e = parse_epoch_line("> 2024 03 15 00 00  0.0000000  0 12")
        self.assertEqual(e["nsat"], 12)
        self.assertEqual(e["flag"], 0)
        self.assertEqual((e["year"], e["month"], e["day"]), (2024, 3, 15))
        self.assertEqual(e["dt"], datetime(2024, 3, 15, 0, 0, 0))

    def test_gps_epoch_zero(self):
        self.assertEqual(gps_time(datetime(1980, 1, 6)), (0, 0.0))

    def test_gps_week_roll(self):
        week, sow = gps_time(datetime(1980, 1, 13, 12, 0, 0))
        self.assertEqual(week, 1)
        self.assertEqual(sow, 43200.0)

    def test_seconds_of_week_range(self):
        sow = seconds_of_week(datetime(2024, 3, 15, 6, 30, 0))
        self.assertGreaterEqual(sow, 0.0)
        self.assertLess(sow, 604800.0)
        self.assertAlmostEqual(sow % 86400.0, 6 * 3600 + 30 * 60, places=6)

    def test_gaps(self):
        epochs = [datetime(2024, 3, 15, 0, 0, 0), datetime(2024, 3, 15, 0, 0, 30),
                  datetime(2024, 3, 15, 0, 2, 0)]
        self.assertEqual(epoch_gaps(epochs, 31.0), [(2, 90.0)])

    def test_bad_line(self):
        with self.assertRaises(ValueError):
            parse_epoch_line("2024 03 15")
        with self.assertRaises(ValueError):
            parse_epoch_line("> 2024 13 15 00 00 0 0 12")


if __name__ == "__main__":
    unittest.main()
