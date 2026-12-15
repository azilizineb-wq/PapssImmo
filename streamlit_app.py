import streamlit as st

st.set_page_config(page_title="PapssImmo", page_icon="🏡", layout="wide")
pg = st.navigation([
    st.Page("accueil.py", title="Accueil", icon="🏡", default=True),
    st.Page("pages/2_Recommandations.py", title="Classement", icon="🎯"),
    st.Page("pages/3_Carte.py", title="Carte", icon="🗺️"),
    st.Page("pages/4_A_propos.py", title="À propos", icon="ℹ️"),
])
pg.run()
