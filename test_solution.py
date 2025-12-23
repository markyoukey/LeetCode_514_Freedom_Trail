import unittest
from solution import Solution


class MyTestCase(unittest.TestCase):
    s = Solution()
    def test_case_1(self):
        ring = "godding"
        key = "gd"
        result = self.s.findRotateSteps(ring, key)
        self.assertEqual(result, 4)  # add assertion here

    def test_case_2(self):
        ring = "godding"
        key = "godding"
        result = self.s.findRotateSteps(ring, key)
        self.assertEqual(result, 13)

    def test_case_3(self):
        ring = "godding"
        key = "gdd"
        result = self.s.findRotateSteps(ring, key)
        self.assertEqual(result, 5)

    def test_case_4(self):
        ring = "godding"
        key = "goddinggodding"
        result = self.s.findRotateSteps(ring, key)
        self.assertEqual(result, 27)

    def test_case_5(self):
        ring = "caotmcaataijjxi"
        key = "oatjiioicitatajtijciocjcaaxaaatmctxamacaamjjx"
        result = self.s.findRotateSteps(ring, key)
        self.assertEqual(result, 137)

if __name__ == '__main__':
    unittest.main()
