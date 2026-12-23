"""TP 1 : partitions, valeurs limites et table de décision."""
import unittest

from regles import louer_voiture, tarif_musee


class TestPartitions(unittest.TestCase):
    def test_une_valeur_par_partition(self):
        cas = [(7, "gratuit"), (15, "demi"), (40, "plein"), (70, "senior")]
        for age, attendu in cas:
            with self.subTest(age=age):
                self.assertEqual(tarif_musee(age), attendu)

    def test_age_negatif(self):
        with self.assertRaises(ValueError):
            tarif_musee(-3)


class TestLimites(unittest.TestCase):
    def test_deux_valeurs(self):
        cas = [(0, "gratuit"), (11, "gratuit"), (12, "demi"), (17, "demi"),
               (18, "plein"), (64, "plein"), (65, "senior")]
        for age, attendu in cas:
            with self.subTest(age=age):
                self.assertEqual(tarif_musee(age), attendu)

    def test_moins_un(self):
        with self.assertRaises(ValueError):
            tarif_musee(-1)


class TestDecision(unittest.TestCase):
    def test_table_complete(self):
        # Colonnes : âge, années de permis, assurance, résultat attendu
        regles = [
            (30, 5, True, "accord"),
            (30, 5, False, "accord"),
            (30, 1, True, "accord avec supplément"),
            (30, 1, False, "refus"),
            (19, 2, True, "refus"),
            (19, 2, False, "refus"),
            (19, 1, True, "refus"),
            (19, 1, False, "refus"),
        ]
        for age, permis, assurance, attendu in regles:
            with self.subTest(age=age, permis=permis, assurance=assurance):
                self.assertEqual(louer_voiture(age, permis, assurance), attendu)


if __name__ == "__main__":
    unittest.main()
