from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import os
import logging
from typing import Optional
from outils.fonctions import div_text_phrase, save_phrases  # Fonctions personnalisées : découpage et sauvegarde

# Configuration du système de logs : affiche les messages à la console et les enregistre dans un fichier
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('text_generation.log'),  # Fichier de log
        logging.StreamHandler()                      # Console
    ]
)

def generer_texte(
        prompt: str,
        modele: str = "distilbert/distilgpt2",
        max_length: int = 350,
        temperature: float = 0.8,
        device: Optional[str] = None
) -> Optional[str]:
    """
    Génère du texte à partir d'un prompt avec gestion robuste des erreurs.

    Args:
        prompt: Texte d'entrée
        modele: Nom du modèle Hugging Face à utiliser
        max_length: Longueur maximale du texte généré
        temperature: Contrôle la créativité du modèle (0.1 = très conservateur, 1.0 = très créatif)
        device: Périphérique utilisé ('cuda', 'cpu', ou auto-détection si None)

    Returns:
        Texte généré (str) ou None en cas d'erreur
    """
    try:
        # Désactivation de Watchdog pour éviter certains bugs avec Streamlit
        os.environ["STREAMLIT_DISABLE_WATCHDOG"] = "true"
        # Détection automatique du périphérique si non précisé
        device = device or ("cuda" if torch.cuda.is_available() else "cpu")

        logging.info(f"Initialisation du modèle {modele} sur {device}...")

        # 1. Chargement du modèle et du tokenizer
        try:
            tokenizer = AutoTokenizer.from_pretrained(modele)
            model = AutoModelForCausalLM.from_pretrained(
                modele,
                torch_dtype=torch.float16 if device == "cuda" else torch.float32,  # Optimisation selon le device
            ).to(device)
        except Exception as e:
            logging.error(f"Erreur de chargement du modèle: {str(e)}")
            return None

        # 2. Préparation du prompt (tokenization)
        try:
            inputs = tokenizer(prompt, return_tensors="pt").to(device)
        except Exception as e:
            logging.error(f"Erreur de tokenization: {str(e)}")
            return None

        # 3. Génération du texte avec paramètres de sampling
        try:
            outputs = model.generate(
                **inputs,
                max_length=max_length,
                temperature=temperature,
                do_sample=True,           # Active le sampling aléatoire
                top_p=0.85,               # Nucleus sampling
                repetition_penalty=1.2,   # Réduction de la répétition
                pad_token_id=tokenizer.eos_token_id
            )
        except Exception as e:
            logging.error(f"Erreur de génération: {str(e)}")
            return None

        # 4. Décodage des tokens en texte
        try:
            texte_genere = tokenizer.decode(outputs[0], skip_special_tokens=True)
            logging.info("Texte généré avec succès")
            return texte_genere
        except Exception as e:
            logging.error(f"Erreur de décodage: {str(e)}")
            return None

    except Exception as e:
        # Gestion d'erreurs inattendues
        logging.critical(f"Erreur inattendue: {str(e)}", exc_info=True)
        return None

def process_and_save_text(prompt: str) -> bool:
    """
    Pipeline complet : Génère un texte, le découpe en phrases, et le sauvegarde

    Args:
        prompt: Texte de départ à donner au modèle

    Returns:
        True si tout s'est bien passé, False sinon
    """
    try:
        # Étape 1 : Génération du texte
        texte = generer_texte(prompt)
        if not texte:
            return False

        # Étape 2 : Découpage du texte en phrases (fonction personnalisée)
        phrases = div_text_phrase(texte)
        if not phrases:
            logging.error("Aucune phrase générée")
            return False

        # Étape 3 : Sauvegarde des phrases (fonction personnalisée)
        save_phrases(phrases)
        return True

    except Exception as e:
        # Gestion d'erreurs générales dans la pipeline
        logging.error(f"Erreur dans le traitement: {str(e)}")
        return False

# Point d'entrée pour test ou exécution directe
if __name__ == "__main__":
    prompt = "Once upon a time "

    if process_and_save_text(prompt):
        print("Opération réussie!")
    else:
        print("Échec de l'opération - voir les logs")
