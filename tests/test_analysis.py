import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from generate_data import generate
import analysis


class AnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = generate(500)

    def test_generation_is_reproducible(self):
        self.assertTrue(generate(200).equals(generate(200)))

    def test_revenue_formula(self):
        row = self.df.iloc[0]
        self.assertAlmostEqual(row.revenue, round(row.unit_price * row.units * (1 - row.discount), 2), places=2)

    def test_totals_are_consistent(self):
        total = self.df.revenue.sum()
        self.assertAlmostEqual(analysis.monthly_revenue(self.df).revenue.sum(), total, places=2)
        self.assertAlmostEqual(analysis.by_category(self.df).revenue.sum(), total, places=2)
        self.assertAlmostEqual(analysis.by_region(self.df)["share_%"].sum(), 100.0, places=6)

    def test_no_missing_values(self):
        self.assertFalse(self.df.isna().any().any())


if __name__ == "__main__":
    unittest.main()
