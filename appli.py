import streamlit as st
import os
from PIL import Image, ImageFilter
from datetime import datetime, timedelta
import random
import time

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Album Familial G1",
    page_icon="👨‍👩‍👧‍👦",
    layout="wide"
)

# ---------------- CONSTANTES ----------------
DOSSIER_PHOTOS = "photos"
MDP_UTILISATEUR = "CHAMAKHI"
MDP_ADMIN = "311270"

os.makedirs(DOSSIER_PHOTOS, exist_ok=True)

# ---------------- SESSION ----------------
if "theme" not in st.session_state:
    st.session_state.theme = "Clair"

if "click_admin" not in st.session_state:
    st.session_state.click_admin = 0

if "admin_mode" not in st.session_state:
    st.session_state.admin_mode = False

if "theme_temp_end" not in st.session_state:
    st.session_state.theme_temp_end = None

# ---------------- STYLE ----------------
def apply_theme():
    if st.session_state.theme == "Sombre":
        st.markdown("""
        <style>
        body {background-color: #1E1E1E; color: white;}
        </style>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <style>
        body {background-color: #FFF8F0; color: black;}
        </style>
        """, unsafe_allow_html=True)

apply_theme()

# ---------------- TITRE 3D ----------------
st.markdown("""
<h1 style='text-align:center;
           font-size:70px;
           color:#FF4B4B;
           text-shadow: 4px 4px 0px #000,
                        6px 6px 10px rgba(0,0,0,0.5);'>
    V.1.0
</h1>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center;'>Album Familial G1</h2>", unsafe_allow_html=True)

# ---------------- PARAMETRES ----------------
with st.sidebar:
    st.markdown("## ⚙ Paramètres")

    theme_switch = st.toggle("Mode sombre")
    st.session_state.theme = "Sombre" if theme_switch else "Clair"

    # 6 clics cachés
    if st.button(" "):
        st.session_state.click_admin += 1

    if st.session_state.click_admin >= 6 and not st.session_state.admin_mode:
        mdp = st.text_input("Mot de passe Admin", type="password")
        if mdp == MDP_ADMIN:
            st.session_state.admin_mode = True
            st.success("Mode ADMIN activé 👑")

# ---------------- AUTH ----------------
password = st.text_input("Mot de passe utilisateur", type="password")

if password != MDP_UTILISATEUR and not st.session_state.admin_mode:
    st.stop()

st.success("Bienvenue dans l'album ❤️")

# ---------------- UPLOAD ----------------
st.markdown("## 📤 Ajouter des photos")

prenom = st.text_input("Ton prénom")
uploaded_files = st.file_uploader("Choisir des images", type=["jpg","png","jpeg"], accept_multiple_files=True)

if uploaded_files and prenom:
    dossier_user = os.path.join(DOSSIER_PHOTOS, prenom)
    os.makedirs(dossier_user, exist_ok=True)

    for file in uploaded_files:
        with open(os.path.join(dossier_user, file.name), "wb") as f:
            f.write(file.getbuffer())

    st.success("Photos ajoutées avec succès 🎉")

# ---------------- AFFICHAGE ----------------
st.markdown("## 📸 Galerie")

for user in os.listdir(DOSSIER_PHOTOS):
    dossier_user = os.path.join(DOSSIER_PHOTOS, user)
    images = os.listdir(dossier_user)

    if images:
        st.markdown(f"### 👤 {user}")
        cols = st.columns(3)

        for i, img_name in enumerate(images):
            img_path = os.path.join(dossier_user, img_name)
            img = Image.open(img_path)

            # Petit effet aléatoire
            if random.random() < 0.2:
                img = img.filter(ImageFilter.GaussianBlur(1))

            with cols[i % 3]:
                st.image(img, use_container_width=True)

                # Admin peut supprimer
                if st.session_state.admin_mode:
                    if st.button(f"Supprimer {img_name}", key=img_path):
                        os.remove(img_path)
                        st.rerun()

# ---------------- PANEL ADMIN ----------------
if st.session_state.admin_mode:
    st.markdown("## 👑 Panel Admin")

    st.markdown("### 🎨 Thème spécial temporaire")

    if st.button("Thème Cœur (10 sec)"):
        st.session_state.theme_temp_end = datetime.now() + timedelta(seconds=10)
        st.markdown("""
        <style>
        body {background-color: pink;}
        </style>
        """, unsafe_allow_html=True)

    if st.button("🎆 Feu d'artifice"):
        st.balloons()

# ---------------- VERIF THEME TEMP ----------------
if st.session_state.theme_temp_end:
    if datetime.now() > st.session_state.theme_temp_end:
        st.session_state.theme_temp_end = None
        st.rerun()
