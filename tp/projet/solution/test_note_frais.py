"""TP 2 : transitions d'état."""
import unittest

from note_frais import NoteFrais, TransitionInterdite


class TestTransitionsValides(unittest.TestCase):
    def test_parcours_complet(self):
        note = NoteFrais()
        parcours = [
            ("soumettre", "Soumise"), ("rejeter", "Rejetée"), ("corriger", "Brouillon"),
            ("soumettre", "Soumise"), ("approuver", "Approuvée"),
        ]
        for evenement, attendu in parcours:
            getattr(note, evenement)()
            self.assertEqual(note.etat, attendu)


CHEMINS = {
    "Brouillon": [],
    "Soumise": ["soumettre"],
    "Rejetée": ["soumettre", "rejeter"],
    "Approuvée": ["soumettre", "approuver"],
}
VALIDES = {("Brouillon", "soumettre"), ("Soumise", "approuver"),
           ("Soumise", "rejeter"), ("Rejetée", "corriger")}
EVENEMENTS = ["soumettre", "approuver", "rejeter", "corriger"]


class TestTransitionsInvalides(unittest.TestCase):
    def test_les_douze_cases_vides(self):
        for etat, chemin in CHEMINS.items():
            for evenement in EVENEMENTS:
                if (etat, evenement) in VALIDES:
                    continue
                with self.subTest(etat=etat, evenement=evenement):
                    note = NoteFrais()
                    for pas in chemin:
                        getattr(note, pas)()
                    with self.assertRaises(TransitionInterdite):
                        getattr(note, evenement)()
                    self.assertEqual(note.etat, etat)


if __name__ == "__main__":
    unittest.main()
