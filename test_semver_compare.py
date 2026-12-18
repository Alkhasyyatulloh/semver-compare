import unittest
from semver_compare import compare, bump
class T(unittest.TestCase):
    def test_compare(self):
        self.assertEqual(compare("1.2.3", "1.10.0"), -1)
        self.assertEqual(compare("2.0.0", "2.0.0-alpha"), 1)
    def test_bump(self): self.assertEqual(bump("v1.2.3", "minor"), "1.3.0")
if __name__ == "__main__": unittest.main()
