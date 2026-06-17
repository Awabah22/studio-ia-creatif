import re
import os

def div_text_phrase(texte):
    """
    On divise le texte en phrase grâce aux ponctuations.
    """
    # Divise sur les fins de phrase avec espace après la ponctuation (point, point d'exclamation, point d'interrogation)
    phrases = re.split(r'(?<=[.!?])\s+', texte.strip())  # texte.strip() enlève les espaces vides au début et à la fin

    # Suppression de phrases trop courtes (moins de 10 caractères)
    phrases = [s.strip() for s in phrases if len(s.strip()) > 10]  # évite de garder des phrases inutiles
    
    return phrases

def save_phrases(phrases, save_dir="data/phrases"):
    """
    Sauvegarde chaque phrase dans un fichier texte distinct.
    """
    # Créer le répertoire s'il n'existe pas déjà
    os.makedirs(save_dir, exist_ok=True)

    # Parcours chaque phrase et sauvegarde dans un fichier texte distinct
    for i, phrase in enumerate(phrases):
        file_path = os.path.join(save_dir, f"phrase{i+1}.txt")  # Crée un chemin pour chaque fichier avec un index
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(phrase)  # Écrit la phrase réelle dans le fichier, pas "phrase"

    # Affichage du nombre de phrases enregistrées
    print(f"{len(phrases)} phrases enregistrées dans {save_dir}")
            