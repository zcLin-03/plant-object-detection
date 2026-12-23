import unittest

from analyze import drop_points


class AblationTests(unittest.TestCase):
    def test_ablation(self):
        for dataset, expected in (("MTDC", 3.6), ("DRPD", 3.5)):
            drops = drop_points(dataset)
            self.assertEqual(drops["without MSRCR"], expected)
            self.assertEqual(max(drops.values()), expected)


    def test_each_variant(self):
        self.assertEqual(drop_points("MTDC"), {"without ECA": 1.3, "without SPPF": 1.9,
                                              "without MSRCR": 3.6})
        self.assertEqual(drop_points("DRPD"), {"without ECA": 1.6, "without SPPF": 2.4,
                                              "without MSRCR": 3.5})
