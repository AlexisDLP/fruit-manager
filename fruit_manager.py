import json
import os


# configuration
# les chemins peuvent être personnalisés via des variables d'environnement
DATA_DIR = os.getenv("FRUIT_DATA_DIR", "data")

# exemple d'inventaire par défaut lorsque le fichier n'est pas présent
DEFAULT_INVENTAIRE = {
    "pommes": 0,
    "poires": 0,
    "bananes": 0,
    "oranges": 0,
    "ananas": 0,
}

# chemins par défaut vers les fichiers utilisés par le gestionnaire
DEFAULT_PATHS = {
    "inventaire": os.path.join(DATA_DIR, "inventaire.json"),
    "tresorerie": os.path.join(DATA_DIR, "tresorerie.txt"),
    "prix": os.path.join(DATA_DIR, "prix.json"),
}


def _ensure_file(path, default_content="", mode="w", encoding="utf-8"):
    """S'assure que le fichier `path` existe.
    Si le répertoire n'existe pas, il est créé.
    Un contenu par défaut peut être écrit si le fichier est absent.
    """
    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    if not os.path.exists(path):
        with open(path, mode, encoding=encoding) as f:
            f.write(default_content)


def ouvrir_inventaire(path=None):
    """Ouvre et retourne l'inventaire depuis `path`.
    Si le chemin n'est pas fourni, on utilise la configuration par défaut.
    Le fichier et ses répertoires sont créés avec un dictionnaire vide si
    le fichier est absent.
    En cas de contenu JSON invalide, on retourne un dictionnaire vide.
    """
    if path is None:
        path = DEFAULT_PATHS["inventaire"]

    # créer le fichier par défaut si nécessaire
    if not os.path.exists(path):
        _ensure_file(path, default_content=json.dumps(DEFAULT_INVENTAIRE))
        # renvoyer un inventaire de démarrage avec quelques fruits
        return DEFAULT_INVENTAIRE.copy()

    try:
        with open(path, "r", encoding="utf-8") as f:
            inventaire = json.load(f)
            return inventaire
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    



def ecrire_inventaire(inventaire, path=None):
    """Écrit l'objet `inventaire` dans `path` au format JSON avec indentation.
    Si le chemin n'est pas fourni, on utilise la configuration par défaut.
    Le répertoire parent est créé automatiquement si nécessaire.
    """
    if path is None:
        path = DEFAULT_PATHS["inventaire"]
    # s'assurer que le dossier existe
    _ensure_file(path, default_content="{}")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inventaire, f, ensure_ascii=False, indent=4)


def ouvrir_tresorerie(path=None):
    """Ouvre et retourne la trésorerie (entier) depuis `path`.
    Si le chemin n'est pas fourni, on utilise la configuration par défaut.
    Le fichier est initialisé à "0" si absent. En cas de contenu invalide,
    on retourne 0.
    """
    if path is None:
        path = DEFAULT_PATHS["tresorerie"]

    if not os.path.exists(path):
        _ensure_file(path, default_content="0")
        return 0

    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if content == "":
                return 0
            return int(content)
    except (FileNotFoundError, ValueError):
        return 0


def ecrire_tresorerie(tresorerie, path=None):
    """Écrit la valeur de la trésorerie (entier) dans `path`.
    Si le chemin n'est pas fourni, on utilise la configuration par défaut.
    """
    if path is None:
        path = DEFAULT_PATHS["tresorerie"]
    _ensure_file(path, default_content="0")
    with open(path, "w", encoding="utf-8") as f:
        f.write(str(int(tresorerie)))


def afficher_tresorerie(tresorerie):
    """Affiche la trésorerie actuelle."""
    print(f"trésorerie actuelle: {tresorerie} €")


def ouvrir_prix(path=None):
    """Ouvre et retourne le dictionnaire des prix depuis `path`.
    Si le chemin n'est pas fourni, on utilise la configuration par défaut.
    Le fichier est créé avec {} si absent.
    En cas de JSON invalide on retourne un dictionnaire vide.
    """
    if path is None:
        path = DEFAULT_PATHS["prix"]

    if not os.path.exists(path):
        _ensure_file(path, default_content="{}")
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            prix = json.load(f)
            return prix
    except (FileNotFoundError, json.JSONDecodeError):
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