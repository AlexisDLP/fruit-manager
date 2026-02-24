import json


def ouvrir_inventaire(path="inventaire.json"):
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

def vendre(inventaire, fruit, quantite):
    """Vend une certaine quantité d'un fruit de l'inventaire."""
    if fruit not in inventaire:
        print(f"✗ Pas assez de {fruit} pour vendre {quantite} quantite")
    elif inventaire[fruit] < quantite:
        print(f"✗ Pas assez de {fruit} pour vendre {quantite} quantite")
    else:
        inventaire[fruit] -= quantite
        print(f"✓ {quantite} unités de {fruit} vendues.")

if __name__ == "__main__":
    inventaire = ouvrir_inventaire()
    afficher_inventaire(inventaire)        
    recolter(inventaire, "bananes", 50)
    vendre(inventaire, "bananes", 5)