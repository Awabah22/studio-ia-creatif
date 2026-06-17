# Importation des modules nécessaires
import os                                # Pour gérer les chemins de fichiers et répertoires
from gtts import gTTS                    # Bibliothèque pour convertir du texte en audio avec Google Text-to-Speech
from pydub import AudioSegment           # Permet de manipuler des fichiers audio (non utilisé ici mais utile pour conversions, fusion, etc.)

# Fonction pour lire les phrases à partir de fichiers texte
def lire_phrases(dossier="data/phrases"):
    """
    Lit toutes les phrases enregistrées dans des fichiers .txt du dossier spécifié.
    
    Args:
        dossier (str): Chemin vers le dossier contenant les fichiers texte.
        
    Returns:
        List[str]: Liste des phrases lues.
    """
    phrases = []
    for fichier in sorted(os.listdir(dossier)):   # Trie les fichiers pour les lire dans un ordre cohérent
        if fichier.endswith(".txt"):              # Ne traite que les fichiers .txt
            chemin = os.path.join(dossier, fichier)
            with open(chemin, 'r', encoding="utf-8") as f:
                phrases.append(f.read().strip())  # Lecture et suppression des espaces inutiles
    return phrases

# Fonction pour générer un fichier audio pour chaque phrase
def generer_audio_phrase(phrases, dossiers_sav="data/audios"):
    """
    Génère un fichier audio (.mp3) pour chaque phrase en utilisant gTTS.
    
    Args:
        phrases (List[str]): Liste de phrases à convertir en audio.
        dossiers_sav (str): Dossier dans lequel sauvegarder les fichiers audio générés.
    
    Returns:
        List[str]: Liste des chemins vers les fichiers audio générés.
    """
    os.makedirs(dossiers_sav, exist_ok=True)  # Crée le dossier s’il n’existe pas
    chemins_audios = []

    for i, phrase in enumerate(phrases):  # Parcours de chaque phrase
        tts = gTTS(text=phrase, lang='fr')  # Initialisation de l'objet gTTS avec la langue française
        chemins_mp3 = os.path.join(dossiers_sav, f"audio_{i+1}.mp3")  # Nom du fichier audio à créer
        tts.save(chemins_mp3)  # Sauvegarde de l'audio au format MP3
        chemins_audios.append(chemins_mp3)  # Enregistre le chemin dans la liste

        print(f"🔉 Audio {i+1} généré pour la phrase : {phrase}")  # Affiche une confirmation dans la console

    return chemins_audios  # Retourne la liste complète des fichiers audio générés
