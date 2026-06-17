import os
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

def creer_video(images_dir="data/images", audios_dir="data/audios", sortie="data/videos/video_finale.mp4"):
    try:
        # Désactivation de certains systèmes de surveillance qui peuvent causer des conflits dans certains environnements
        os.environ["STREAMLIT_DISABLE_WATCHDOG"] = "true"
        os.environ["IMAGEIO_FFMPEG_NO_ASYNC"] = "1"
        
        # Récupération des fichiers image (.png, .jpg) et audio (.mp3) depuis les dossiers spécifiés
        images = sorted([f for f in os.listdir(images_dir) if f.lower().endswith(('.png', '.jpg'))])
        audios = sorted([f for f in os.listdir(audios_dir) if f.lower().endswith('.mp3')])
        
        # Vérifie que le nombre d'images correspond au nombre de fichiers audio
        if len(images) != len(audios):
            raise ValueError(f"Erreur: {len(images)} images mais {len(audios)} audios")

        clips = []  # Liste pour stocker les clips vidéo
        total_duration = 0  # Durée totale de la vidéo (max 30 secondes)

        # Création d'un clip pour chaque paire image/audio
        for img_name, audio_name in zip(images, audios):
            if total_duration >= 30:
                break  # Stop si on dépasse 30 secondes

            # Chemins complets des fichiers image et audio
            img_path = os.path.join(images_dir, img_name)
            audio_path = os.path.join(audios_dir, audio_name)

            # Chargement des fichiers
            audio_clip = AudioFileClip(audio_path)
            image_clip = ImageClip(img_path).set_duration(audio_clip.duration)

            # Si l'ajout dépasse la limite, on coupe l'audio et l'image
            if total_duration + audio_clip.duration > 30:
                remaining = 30 - total_duration
                audio_clip = audio_clip.subclip(0, remaining)
                image_clip = image_clip.set_duration(remaining)

            # Association de l'audio avec l'image
            clips.append(image_clip.set_audio(audio_clip))
            total_duration += audio_clip.duration

            print(f"✓ {img_name} + {audio_name} ({audio_clip.duration:.1f}s) | Total: {total_duration:.1f}s")

        # Création du dossier de sortie s'il n'existe pas
        os.makedirs(os.path.dirname(sortie), exist_ok=True)

        # Fusion des clips en une seule vidéo
        final_video = concatenate_videoclips(clips)

        # Export de la vidéo avec codec vidéo et audio spécifiés
        final_video.write_videofile(
            sortie,
            fps=24,
            codec="libx264",
            audio_codec="aac",
            threads=4
        )

        print(f"\n Vidéo générée ({final_video.duration:.1f}s) : {sortie}")
        return True

    except Exception as e:
        # Gestion des erreurs avec affichage
        print(f"\n Erreur : {str(e)}")
        return False

# Exécution directe du script pour test
if __name__ == "__main__":
    creer_video()
