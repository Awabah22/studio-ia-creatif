# Importation des bibliothèques nécessaires
import os                               # Pour la gestion des fichiers et répertoires
from diffusers import StableDiffusionPipeline  # Pour utiliser le modèle Stable Diffusion
import torch                            # Pour manipuler les tenseurs et choisir le device
from PIL import Image                   # Pour manipuler les images (sauvegarde, affichage)

# Initialisation du modèle une seule fois pour gagner en performance
pipe = StableDiffusionPipeline.from_pretrained(
    "Lykon/dreamshaper-8",   # Remplacement avec le modèle DreamShaper v8
    torch_dtype=torch.float32           # Format de calcul des tenseurs (ici, en float32 pour CPU)
)

pipe = pipe.to("cpu")  # Envoi du modèle sur le CPU (utile si tu n’as pas de GPU)

# Cette fonction lit toutes les phrases enregistrées dans le dossier `data/phrases`
def lire_phrases(dossier="data/phrases"):
    """
    Lit toutes les phrases enregistrées dans les fichiers texte d’un dossier.
    
    Args:
        dossier (str): Chemin du dossier contenant les fichiers .txt.
    
    Returns:
        List[str]: Liste de toutes les phrases lues.
    """
    phrases = []
    for fichier in sorted(os.listdir(dossier)):  # Parcours trié des fichiers dans le dossier
        if fichier.endswith(".txt"):             # Ne traiter que les fichiers texte
            chemin = os.path.join(dossier, fichier)
            with open(chemin, "r", encoding="utf-8") as f:
                phrases.append(f.read().strip())  # Lecture et nettoyage de chaque phrase

    return phrases

# Cette fonction génère une image pour chaque phrase fournie
def generer_images_phrases(phrases, dossiers_sav="data/images"):
    """
    Génère une image pour chaque phrase fournie à l'aide de DreamShaper v8.
    
    Args:
        phrases (List[str]): Liste de phrases à illustrer.
        dossiers_sav (str): Dossier où sauvegarder les images générées.
    
    Returns:
        List[str]: Chemins des images générées.
    """
    os.makedirs(dossiers_sav, exist_ok=True)  # Crée le dossier s’il n’existe pas
    chemins_images = []

    for i, phrase in enumerate(phrases):  # Parcours de chaque phrase
        image = pipe(
            phrase,
            num_inference_steps=50,    # Nombre d'étapes pour raffiner l'image (ajusté pour une meilleure qualité)
            guidance_scale=8.5         # Force avec laquelle le modèle suit la phrase (ajusté pour une meilleure correspondance)
        ).images[0]                    # Récupère la première image générée

        chemin_image = os.path.join(dossiers_sav, f"image_{i+1}.png")  # Nom du fichier image
        image.save(chemin_image)  # Sauvegarde de l'image sur disque
        chemins_images.append(chemin_image)  # Ajout du chemin à la liste

        print(f"Image {i+1} générée pour la phrase: {phrase}")  # Log console

    return chemins_images  # Retourne la liste des chemins générés

# Point d’entrée du script (exécution directe)
if __name__ == "__main__":
    phrases = lire_phrases()                    # Chargement des phrases
    generer_images_phrases(phrases)             # Génération des images
