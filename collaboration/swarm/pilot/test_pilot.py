import unittest
from verify import *


class Tests(unittest.TestCase):
    def test_distance(self):
        forms = [
            "".join(p) for k in range(5) for p in itertools.product("ad", repeat=k)
        ]
        for a, b in itertools.product(forms, repeat=2):
            self.assertEqual(one(a, b), distance(a, b) == 1)

    def test_no_bridge(self):
        self.assertIsNone(
            page({i: ["daiin"] for i in [1, 2, 4, 5, 6]}, random.Random(1), 0)
        )

    def test_bilateral_exclusion(self):
        d = {
            1: ["daiin", "qokxy"],
            2: ["s"],
            3: ["s"],
            4: ["dain", "qokey"],
            5: ["daiin", "qokey", "dain", "dain", "aiin", "s"],
        }
        self.assertEqual(page(d, random.Random(1), 0)[0], [5, 3, 1, 5, 1, 4, 1, 0, 1])

    def test_balance(self):
        u, v = matched("daiin", ["daiir", "other", "thing"], ["daiir"])
        self.assertAlmostEqual(u, 1 / 3)
        self.assertEqual(v, 1)
        self.assertIsNone(matched("daiin", ["dain"], ["daiir"]))


if __name__ == "__main__":
    unittest.main()
