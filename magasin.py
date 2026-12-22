from abc import ABC, abstractmethod

# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes
# ============================================================

class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    def _initialiser(cls):
        cls()._ventes = []

    def enregistrer_vente(employe_nom: str, montant: float, categorie: str) -> None:
        RegistreVentes()._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie() -> dict:
        totaux = {}
        for v in RegistreVentes()._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    @staticmethod
    def historique() -> list:
        return list(RegistreVentes()._ventes)

    @staticmethod
    def ventes_par_employe(employe_nom: str) -> list:
        return [v for v in RegistreVentes()._ventes if v["employe"] == employe_nom]

    @staticmethod
    def transactions_par_employe(employe_nom: str) -> int:
        return len(RegistreVentes().ventes_par_employe(employe_nom))

    



# ============================================================
# Composant et Composite Ventes
# ============================================================

class ComposantVentes(ABC):

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass


class CompositeVentes(ComposantVentes):
    def __init__(self, nom: str):
        self.nom = nom
        self._enfants: list[ComposantVentes] = []

    def ajouter(self, composant: ComposantVentes) -> None:
        self._enfants.append(composant)

    def ventes_totales(self) -> float:
        total = 0.0
        for c in self._enfants:
            total += c.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for c in self._enfants:
            count += c.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}Composite — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for c in self._enfants:
            c.afficher(indent + 1)



# ============================================================
# Feuille Employe
# ============================================================


class FeuilleVentes(ComposantVentes):
    pass


class Employe(FeuilleVentes):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        registre = RegistreVentes()
        ventes = registre.ventes_par_employe(self._nom)
        total = sum(v["montant"] for v in ventes)
        return total

    def nombre_transactions(self) -> int:
        registre = RegistreVentes()
        return registre.transactions_par_employe(self._nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(CompositeVentes):
    pass


# ============================================================
# Region
# ============================================================

class Region(CompositeVentes):
    pass


# ============================================================
# Compagnie
# ============================================================

class Compagnie(CompositeVentes):
    pass


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    RegistreVentes.enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    RegistreVentes.enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    RegistreVentes.enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    RegistreVentes.enregistrer_vente("Carol", 44.00, "Jeux de société")
    RegistreVentes.enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter_employe(alice)
    montreal.ajouter_employe(bob)

    laval = Succursale("Laval")
    laval.ajouter_employe(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter_succursale(montreal)
    quebec.ajouter_succursale(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter_region(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {RegistreVentes.total_par_categorie()}")
