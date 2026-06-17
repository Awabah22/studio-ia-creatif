# app.py - Version avec design moderne
import os
import streamlit as st
from outils.text_generation import generer_texte
from outils.image_generation import lire_phrases, generer_images_phrases
from outils.video_generation import creer_video
from outils.audio_generation import lire_phrases, generer_audio_phrase
from outils.fonctions import div_text_phrase, save_phrases
from huggingface_hub import login
from dotenv import load_dotenv 
import time

load_dotenv()

# ───────────────────────────────────────────────────────────────
# 1. Configuration environnementale
# ───────────────────────────────────────────────────────────────
os.environ.update({
    "STREAMLIT_DISABLE_WATCHDOG": "true",
    "STREAMLIT_WATCHER_TYPE": "none",
    "PYTORCH_NO_CUDA_MEMORY_CACHING": "1"
})

# ───────────────────────────────────────────────────────────────
# 2. Connexion à Hugging Face
# ───────────────────────────────────────────────────────────────
hf_token = os.getenv("HUGGINGFACE_TOKEN")
if hf_token:
    login(token=hf_token)
else:
    st.error("Token Hugging Face non trouvé dans .env")

# ───────────────────────────────────────────────────────────────
# 3. Configuration de la page Streamlit
# ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Studio IA - Générateur Multimédia",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ───────────────────────────────────────────────────────────────
# 4. Style CSS Avancé
# ───────────────────────────────────────────────────────────────
st.markdown("""
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        * {
            font-family: 'Inter', sans-serif;
        }
        
        /* Masquer le menu Streamlit par défaut */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        .main {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 0rem 1rem;
        }
        
        /* En-tête personnalisé */
        .custom-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 20px;
            margin-bottom: 2rem;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
            text-align: center;
            color: white;
        }
        
        .custom-header h1 {
            font-size: 3rem;
            font-weight: 800;
            margin: 0;
            background: linear-gradient(135deg, #ffffff 0%, #e0e0e0 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .custom-header p {
            font-size: 1.2rem;
            opacity: 0.9;
            margin-top: 0.5rem;
            -webkit-text-fill-color: white;
        }
        
        /* Cartes modernes */
        .modern-card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 1.5rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            height: 100%;
        }
        
        .modern-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
        }
        
        /* Zone de texte stylisée */
        .stTextArea textarea {
            border-radius: 12px !important;
            border: 2px solid #e0e0e0 !important;
            transition: border-color 0.3s ease, box-shadow 0.3s ease !important;
            font-size: 1rem !important;
            padding: 1rem !important;
            background: white !important;
        }
        
        .stTextArea textarea:focus {
            border-color: #667eea !important;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2) !important;
        }
        
        /* Bouton principal */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.75rem 2rem !important;
            font-weight: 600 !important;
            font-size: 1.1rem !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
            width: 100% !important;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6) !important;
        }
        
        .stButton > button:active {
            transform: scale(0.98) !important;
        }
        
        /* Conteneur de contenu généré */
        .generated-content {
            background: white;
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
            border-left: 4px solid #667eea;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
            line-height: 1.8;
            font-size: 1.05rem;
        }
        
        /* Badges de statut */
        .status-badge {
            display: inline-block;
            padding: 0.3rem 0.8rem;
            border-radius: 50px;
            font-size: 0.85rem;
            font-weight: 600;
            margin: 0.2rem;
        }
        
        .status-success {
            background: #d4edda;
            color: #155724;
        }
        
        .status-info {
            background: #d1ecf1;
            color: #0c5460;
        }
        
        .status-warning {
            background: #fff3cd;
            color: #856404;
        }
        
        /* Animation de chargement */
        @keyframes pulse {
            0% { opacity: 0.6; }
            50% { opacity: 1; }
            100% { opacity: 0.6; }
        }
        
        .loading-text {
            animation: pulse 1.5s ease-in-out infinite;
        }
        
        /* Conteneur vidéo */
        .video-container {
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
            background: black;
            margin: 1rem 0;
        }
        
        /* Pied de page */
        .custom-footer {
            text-align: center;
            padding: 2rem;
            margin-top: 2rem;
            color: #6c757d;
            border-top: 1px solid rgba(255,255,255,0.3);
        }
        
        .custom-footer a {
            color: #667eea;
            text-decoration: none;
            font-weight: 500;
        }
        
        /* Progress bar personnalisée */
        .stProgress > div > div {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        }
        
        /* Expander personnalisé */
        .streamlit-expanderHeader {
            background: rgba(255,255,255,0.9) !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            border: 1px solid #e0e0e0 !important;
        }
        
        .streamlit-expanderContent {
            background: rgba(255,255,255,0.95) !important;
            border-radius: 0 0 12px 12px !important;
            border: 1px solid #e0e0e0 !important;
            border-top: none !important;
        }
        
        /* Badge de génération */
        .gen-badge {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 0.2rem 0.8rem;
            border-radius: 50px;
            font-size: 0.8rem;
            font-weight: 600;
            display: inline-block;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .custom-header h1 {
                font-size: 2rem;
            }
            .custom-header {
                padding: 1.5rem;
            }
        }
    </style>
""", unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# 5. En-tête personnalisé
# ───────────────────────────────────────────────────────────────
st.markdown("""
    <div class="custom-header">
        <h1>🎬 Studio IA Créatif</h1>
        <p>Générez des vidéos uniques à partir de simples idées en un clic</p>
        <div style="margin-top: 1rem;">
            <span class="status-badge status-success">✨ IA Générative</span>
            <span class="status-badge status-info">🎥 Vidéo</span>
            <span class="status-badge status-warning">🎵 Audio</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# 6. Initialisation des variables d'état
# ───────────────────────────────────────────────────────────────
if 'generated_text' not in st.session_state:
    st.session_state.generated_text = ""
if 'video_ready' not in st.session_state:
    st.session_state.video_ready = False
if 'generation_steps' not in st.session_state:
    st.session_state.generation_steps = []
if 'is_generating' not in st.session_state:
    st.session_state.is_generating = False

# ───────────────────────────────────────────────────────────────
# 7. Layout principal avec colonnes
# ───────────────────────────────────────────────────────────────
col_left, col_right = st.columns([1, 1], gap="large")

# ───────────────────────────────────────────────────────────────
# 8. Colonne Gauche - Génération
# ───────────────────────────────────────────────────────────────
with col_left:
    with st.container():
        st.markdown('<div class="modern-card">', unsafe_allow_html=True)
        
        # En-tête de la carte
        st.markdown("""
            <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 1.5rem;">
                <span style="font-size: 2rem;">✍️</span>
                <h3 style="margin: 0; font-weight: 700;">Générateur de Contenu</h3>
                <span class="gen-badge">IA</span>
            </div>
        """, unsafe_allow_html=True)
        
        # Zone de texte avec placeholder amélioré
        prompt = st.text_area(
            "💡 Votre idée créative",
            "Once upon a time in a world where artificial intelligence could create stories...",
            height=150,
            help="Décrivez ce que vous voulez que l'IA génère. Soyez créatif !",
            placeholder="Exemple: Un voyage dans l'espace avec des robots..."
        )
        
        # Métriques supplémentaires
        col_metrics1, col_metrics2, col_metrics3 = st.columns(3)
        with col_metrics1:
            st.metric("📝 Longueur", f"{len(prompt)} caractères")
        with col_metrics2:
            st.metric("🎯 Mode", "Créatif")
        with col_metrics3:
            st.metric("⚡ Statut", "Prêt" if not st.session_state.is_generating else "En cours...")
        
        # Bouton de génération avec icône
        generate_button = st.button(
            "🚀 Générer le contenu",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.is_generating
        )
        
        if generate_button:
            st.session_state.is_generating = True
            st.session_state.generation_steps = []
            
            with st.spinner("🎨 Création en cours..."):
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    # Étape 1: Génération du texte
                    status_text.markdown("**📝 Étape 1/4 : Génération du texte...**")
                    progress_bar.progress(10)
                    texte = generer_texte(prompt)
                    
                    if texte:
                        st.session_state.generated_text = texte
                        status_text.markdown("**✅ Texte généré avec succès !**")
                        progress_bar.progress(30)
                        
                        # Étape 2: Découpage et sauvegarde
                        status_text.markdown("**✂️ Étape 2/4 : Préparation du contenu...**")
                        phrases = div_text_phrase(texte)[:10]
                        save_phrases(phrases)
                        progress_bar.progress(50)
                        
                        # Étape 3: Génération des images
                        status_text.markdown("**🖼️ Étape 3/4 : Génération des images...**")
                        phrases = lire_phrases()
                        generer_images_phrases(phrases[:10])
                        progress_bar.progress(70)
                        
                        # Étape 4: Génération audio et vidéo
                        status_text.markdown("**🎵 Étape 4/4 : Création de la vidéo...**")
                        generer_audio_phrase(phrases)
                        progress_bar.progress(85)
                        
                        if creer_video():
                            st.session_state.video_ready = True
                            progress_bar.progress(100)
                            status_text.markdown("**🎉 Vidéo générée avec succès !**")
                            
                            # Sauvegarde du texte
                            with open("text_generer.txt", "w", encoding="utf-8") as f:
                                f.write(f"Prompt: {prompt}\n\nTexte généré:\n{texte}")
                            
                            time.sleep(0.5)
                            st.session_state.is_generating = False
                            st.rerun()
                        else:
                            st.error("❌ Erreur lors de la création de la vidéo")
                            st.session_state.is_generating = False
                    else:
                        st.error("❌ Erreur lors de la génération du texte")
                        st.session_state.is_generating = False
                        
                except Exception as e:
                    st.error(f"❌ Une erreur est survenue : {str(e)}")
                    st.session_state.is_generating = False
        
        # Affichage du texte généré
        if st.session_state.generated_text:
            with st.expander("📖 Texte généré", expanded=True):
                st.markdown(
                    f'<div class="generated-content">{st.session_state.generated_text}</div>',
                    unsafe_allow_html=True
                )
                
                # Statistiques du texte
                words = len(st.session_state.generated_text.split())
                chars = len(st.session_state.generated_text)
                st.caption(f"📊 {words} mots · {chars} caractères")
        
        st.markdown('</div>', unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# 9. Colonne Droite - Visualisation
# ───────────────────────────────────────────────────────────────
with col_right:
    with st.container():
        st.markdown('<div class="modern-card">', unsafe_allow_html=True)
        
        st.markdown("""
            <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 1.5rem;">
                <span style="font-size: 2rem;">🎥</span>
                <h3 style="margin: 0; font-weight: 700;">Prévisualisation</h3>
                <span class="gen-badge">HD</span>
            </div>
        """, unsafe_allow_html=True)
        
        # Vérification de la vidéo
        video_path = "data/videos/video_finale.mp4"
        
        if st.session_state.video_ready and os.path.exists(video_path):
            # Informations sur la vidéo
            video_size = os.path.getsize(video_path) / (1024 * 1024)  # Taille en MB
            st.caption(f"📹 Taille: {video_size:.1f} MB")
            
            # Lecteur vidéo amélioré
            st.markdown('<div class="video-container">', unsafe_allow_html=True)
            st.video(video_path)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Boutons d'action
            col_btn1, col_btn2 = st.columns(2)
            
            with col_btn1:
                with open(video_path, "rb") as f:
                    st.download_button(
                        label="📥 Télécharger",
                        data=f,
                        file_name="video_generee.mp4",
                        mime="video/mp4",
                        use_container_width=True
                    )
            
            with col_btn2:
                if st.button("🔄 Regénérer", use_container_width=True):
                    st.session_state.video_ready = False
                    st.rerun()
            
            # Métriques de la vidéo
            col_metrics_a, col_metrics_b, col_metrics_c = st.columns(3)
            with col_metrics_a:
                st.metric("⏱️ Durée", "~30s")
            with col_metrics_b:
                st.metric("🎞️ FPS", "24")
            with col_metrics_c:
                st.metric("📹 Résolution", "HD")
                
        else:
            # État par défaut - pas de vidéo
            st.markdown("""
                <div style="text-align: center; padding: 3rem 1rem;">
                    <div style="font-size: 5rem; margin-bottom: 1rem;">🎬</div>
                    <h4 style="color: #6c757d; font-weight: 600;">Aucune vidéo disponible</h4>
                    <p style="color: #6c757d;">Entrez un prompt et cliquez sur "Générer le contenu"</p>
                    <div style="margin-top: 1rem;">
                        <span class="status-badge status-info">💡 Conseil: Soyez créatif dans votre prompt</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Image de placeholder avec animation
            st.image(
                "https://media.giphy.com/media/3o7aCTPPm4OHfRLSH6/giphy.gif",
                caption="Prêt à créer votre vidéo !",
                use_container_width=True
            )
        
        st.markdown('</div>', unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# 10. Section d'informations supplémentaires
# ───────────────────────────────────────────────────────────────
with st.expander("ℹ️ Informations sur le projet", expanded=False):
    col_info1, col_info2, col_info3 = st.columns(3)
    
    with col_info1:
        st.markdown("""
            **🛠️ Technologies**
            - Streamlit
            - Hugging Face
            - Stable Diffusion
            - MoviePy
        """)
    
    with col_info2:
        st.markdown("""
            **✨ Fonctionnalités**
            - Génération de texte
            - Création d'images
            - Synthèse vocale
            - Montage vidéo
        """)
    
    with col_info3:
        st.markdown("""
            **📊 Statistiques**
            - 10 images générées
            - 10 fichiers audio
            - Vidéo 30 secondes
            - Qualité HD
        """)

# ───────────────────────────────────────────────────────────────
# 11. Pied de page amélioré
# ───────────────────────────────────────────────────────────────
st.markdown("""
    <div class="custom-footer">
        <p style="font-size: 1.1rem; font-weight: 500; color: #667eea;">
            🚀 Studio IA Créatif v2.0
        </p>
        <p style="font-size: 0.9rem;">
            Développé avec ❤️ utilisant Streamlit, MoviePy et l'IA Générative
        </p>
        <p style="font-size: 0.8rem; opacity: 0.7;">
            © 2024 - Tous droits réservés
        </p>
    </div>
""", unsafe_allow_html=True)