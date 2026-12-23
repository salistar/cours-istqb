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


# À toi : ajoute la classe TestLimites (étape 3), puis la classe TestDecision (étape 4).


if __name__ == "__main__":
    unittest.main()
