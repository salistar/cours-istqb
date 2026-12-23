"""TP 2 : transitions d'état."""
import unittest

from note_frais import NoteFrais, TransitionInterdite


class TestTransitionsValides(unittest.TestCase):
    def test_parcours_complet(self):
        note = NoteFrais()
        # À toi : complète la liste pour exercer les 4 transitions valides en un seul test.
        parcours = [("soumettre", "Soumise"), ("approuver", "Approuvée")]
        for evenement, attendu in parcours:
            getattr(note, evenement)()
            self.assertEqual(note.etat, attendu)


# À toi : ajoute la classe TestTransitionsInvalides (étape 3).


if __name__ == "__main__":
    unittest.main()
