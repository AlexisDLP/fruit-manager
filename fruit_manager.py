import json


def ouvrir_inventaire(path="data/inventaire.json"):
    """Ouvre et retourne l'inventaire depuis `path`.
    Si le fichier n'existe pas ou est invalide, retourne un dictionnaire vide.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            inventaire = json.load(f)
            return inventaire
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}
    



def ecrire_inventaire(inventaire, path="inventaire.json"):
    """Écrit l'objet `inventaire` dans `path` au format JSON avec indentation."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inventaire, f, ensure_ascii=False, indent=4)


def ouvrir_tresorerie(path="data/tresorerie.txt"):
    """Ouvre et retourne la trésorerie (entier) depuis `path`.
    Si le fichier n'existe pas ou est invalide, retourne 0.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if content == "":
                return 0
            return int(content)
    except FileNotFoundError:
        return 0
    except ValueError:
        return 0


def ecrire_tresorerie(tresorerie, path="data/tresorerie.txt"):
    """Écrit la valeur de la trésorerie (entier) dans `path`."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(str(int(tresorerie)))


def afficher_tresorerie(tresorerie):
    """Affiche la trésorerie actuelle."""
    print(f"trésorerie actuelle: {tresorerie} €")


def ouvrir_prix(path="data/prix.json"):
    """Ouvre et retourne le dictionnaire des prix depuis `path`.
    Si le fichier n'existe pas ou est invalide, retourne un dictionnaire vide.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            prix = json.load(f)
            return prix
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


def afficher_inventaire(inventaire):
    """Affiche l'inventaire actuel de la plantation."""
    print("inventaire actuel de la plantation")
    for item, valeur in inventaire.items():
        print(f"{item}: {valeur} unités")


def recolter(inventaire, fruit, quantite):
    """Ajoute une certaine quantité d'un fruit à l'inventaire."""
    if fruit in inventaire:
        inventaire[fruit] += quantite
        print(f"✓ {quantite} unités de {fruit} ajoutées à l'inventaire.")
    else:
        inventaire[fruit] = quantite
        print(f"✓ Nouveau fruit '{fruit}' ajouté avec {quantite} unités.")

def vendre(inventaire, fruit, quantite, tresorerie=0, prix=None):
    """Vend une certaine quantité d'un fruit de l'inventaire et met à jour la trésorerie.

    Retourne un tuple (inventaire, tresorerie).
    La trésorerie augmente de (prix du fruit * quantité). Si le prix est introuvable,
    on utilise 1 € par unité par défaut.
    """
    if fruit not in inventaire:
        print(f"✗ Pas assez de {fruit} pour vendre {quantite} quantite")
        return inventaire, tresorerie
    elif inventaire[fruit] < quantite:
        print(f"✗ Pas assez de {fruit} pour vendre {quantite} quantite")
        return inventaire, tresorerie
    else:
        inventaire[fruit] -= quantite
        unit_price = 1
        if isinstance(prix, dict) and fruit in prix:
            try:
                unit_price = float(prix[fruit])
            except (TypeError, ValueError):
                unit_price = 1
        gain = unit_price * float(quantite)
        tresorerie = float(tresorerie) + gain
        # Afficher avec 2 décimales si nécessaire
        print(f"✓ {quantite} unités de {fruit} vendues. +{gain:.2f} €")
        return inventaire, tresorerie

if __name__ == "__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    prix = ouvrir_prix()

    afficher_inventaire(inventaire)
    afficher_tresorerie(tresorerie)

    recolter(inventaire, "bananes", 50)

    inventaire, tresorerie = vendre(inventaire, "bananes", 5, tresorerie, prix=prix)

    # Enregistrer les changements
    ecrire_inventaire(inventaire, path="data/inventaire.json")
    ecrire_tresorerie(tresorerie, path="data/tresorerie.txt")

    # Afficher état final
    print("\nEtat final:")
    afficher_inventaire(inventaire)
    afficher_tresorerie(tresorerie)