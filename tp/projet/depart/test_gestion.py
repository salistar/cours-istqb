"""Contrôle du TP 4 : ces tests passent quand gestion.py est juste."""
import unittest

import gestion as g


class TestGestion(unittest.TestCase):
    def test_trois_points(self):
        self.assertEqual(g.trois_points(8, 14, 32), (16, 4))

    def test_taux_detection(self):
        self.assertAlmostEqual(g.taux_detection(45, 5), 90)

    def test_risques(self):
        ordre = [r[0] for r in g.classer_risques(g.lire("risques.csv"))]
        self.assertEqual(ordre, ["R1", "R4", "R2", "R3"])

    def test_couverture(self):
        self.assertEqual(g.ordre_couverture(g.lire("tests.csv"))[:3], ["T2", "T3", "T4"])

    def test_priorite(self):
        self.assertEqual(g.ordre_priorite(g.lire("tests.csv")), ["T4", "T5", "T2", "T1", "T3"])


if __name__ == "__main__":
    unittest.main()
