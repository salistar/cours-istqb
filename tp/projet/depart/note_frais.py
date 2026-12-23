"""Note de frais du TP 2. Un défaut est caché exprès dans ce fichier."""


class TransitionInterdite(Exception):
    pass


class NoteFrais:
    def __init__(self):
        self.etat = "Brouillon"

    def soumettre(self):
        self._passer(["Brouillon"], "Soumise")

    def approuver(self):
        self._passer(["Soumise", "Rejetée"], "Approuvée")

    def rejeter(self):
        self._passer(["Soumise"], "Rejetée")

    def corriger(self):
        self._passer(["Rejetée"], "Brouillon")

    def _passer(self, depuis, vers):
        if self.etat not in depuis:
            raise TransitionInterdite(f"{self.etat} vers {vers}")
        self.etat = vers
