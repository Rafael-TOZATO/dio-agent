import unittest

from tools.risk_triage import classify_risk


class RiskTriageTests(unittest.TestCase):
    def test_low_risk(self):
        self.assertEqual(classify_risk("baixo", "baixa")["severity"], "baixa")

    def test_medium_risk(self):
        self.assertEqual(classify_risk("medio", "media")["severity"], "media")

    def test_high_risk(self):
        self.assertEqual(classify_risk("alto", "media")["severity"], "alta")

    def test_critical_risk(self):
        self.assertEqual(classify_risk("alto", "alta")["severity"], "critica")

    def test_invalid_impact_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_risk("critico", "alta")

    def test_invalid_probability_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_risk("alto", "provavel")


if __name__ == "__main__":
    unittest.main()
