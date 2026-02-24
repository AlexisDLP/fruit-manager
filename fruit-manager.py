inventaire = {
    "bananes": 120,
    "mangues": 85,
    "ananas": 45,
    "noix de coco": 60,
    "papayes": 30
}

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
    afficher_inventaire(inventaire)        
    recolter(inventaire, "bananes", 50)
    vendre(inventaire, "bananes", 5)