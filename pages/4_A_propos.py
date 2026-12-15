import streamlit as st
from core import STYLE

st.set_page_config(page_title="PapssImmo – À propos", page_icon="ℹ️", layout="wide")
st.markdown(STYLE, unsafe_allow_html=True)
st.title("ℹ️ À propos")

st.markdown("""
**PapssImmo** est un prototype d'aide à la décision pour choisir une commune d'Île-de-France
selon son budget, sa famille et ses priorités.

#### Méthode
- Chaque commune reçoit une note de 0 à 10 sur sept critères : transports, écoles, sécurité, nature, dynamisme, prix abordable et calme.
- Les communes hors budget (prix au m² × surface) ou trop éloignées de Paris sont écartées.
- Le score est la moyenne pondérée des notes, avec vos pondérations, ajustées selon l'âge du couple et des enfants
  (plus de poids aux écoles et à la sécurité avec de jeunes enfants, par exemple).

#### Données
Les notes et les prix au m² de cette version sont **indicatifs** et ont été saisis à la main pour 10 communes.
Prochaine étape : les remplacer par des sources ouvertes (DVF pour les prix, Île-de-France Mobilités pour les transports,
données de l'Éducation nationale pour les écoles).

#### Technologies
Python · Streamlit · pandas · Plotly · Folium
""")
