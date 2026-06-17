# 🎬 Générateur Multimédia IA

Application Streamlit qui génère des vidéos à partir de prompts texte en utilisant l'IA.

# Utilisation
Entrez un prompt créatif dans la zone de texte
Cliquez sur "Générer le contenu"
L'IA va :
Générer un texte
Créer des images pour chaque phrase
Produire des fichiers audio
Assembler le tout en une vidéo

Visualisez et téléchargez votre vidéo
## Fonctionnalités
- Génération de texte avec DistilGPT2
- Génération d'images avec Stable Diffusion (DreamShaper)
- Synthèse vocale avec Google TTS
- Création de vidéos avec MoviePy

## Installation

1. Cloner le projet :
```bash
git clone [votre-url-github]
cd [nom-du-projet]

2.Créer un environnement virtuel (optionnel mais recommandé)
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate

3.Installer les dépendances 
pip install -r requirements.txt
ou bien 
python -m pip install streamlit torch transformers diffusers accelerate moviepy gTTS pydub Pillow huggingface-hub sentencepiece protobuf python-dotenv
#Configuration
Token Hugging Face : Obtenez votre token sur huggingface.co/settings/tokens

# Exécution
Lancer l'application Streamlit :
bash
python -m streamlit run app.py
L'application s'ouvrira dans votre navigateur sur http://localhost:8501

# Structure du projet
app.py : Interface utilisateur Streamlit
outils/ : Modules de génération (texte, image, audio, vidéo)
data/ : Dossiers pour les fichiers générés

# Notes importantes
La génération d'images peut être lente sur CPU
La vidéo finale est limitée à 30 secondes
Les fichiers générés sont sauvegardés dans le dossier data/

# Technologies utilisées
Streamlit
Hugging Face Transformers
Stable Diffusion
MoviePy
gTTS

#Problèmes potentiels et solutions
Erreur de mémoire : Si vous avez des problèmes de mémoire, réduisez max_length dans text_generation.py
Erreur MoviePy : Assurez-vous d'avoir FFmpeg installé :
Sur Ubuntu/Debian : sudo apt-get install ffmpeg
Sur macOS : brew install ffmpeg
Sur Windows : Téléchargez depuis ffmpeg.org
Erreur de token : Vérifiez que votre token Hugging Face est valide