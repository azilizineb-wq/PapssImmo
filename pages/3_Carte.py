import folium
import streamlit as st
from streamlit_folium import st_folium
from core import STYLE, compute_scores, sidebar

st.set_page_config(page_title="PapssImmo – Carte", page_icon="🗺️", layout="wide")
st.markdown(STYLE, unsafe_allow_html=True)
p = sidebar()
st.title("🗺️ Carte des communes compatibles")

res = compute_scores(p)
if res.empty:
    st.warning("Aucune commune à afficher : élargissez vos critères dans la barre latérale.")
    st.stop()

def couleur(score):
    return "green" if score >= 7.5 else "orange" if score >= 6 else "red"

m = folium.Map(location=[48.86, 2.35], zoom_start=10, tiles="cartodbpositron")
folium.Marker([48.8566, 2.3522], tooltip="Paris", icon=folium.Icon(color="gray", icon="star")).add_to(m)
for i, r in res.iterrows():
    folium.Marker(
        [r["Lat"], r["Lon"]],
        tooltip=f"{i + 1}. {r['Commune']} — {r['Score']:.1f}/10",
        popup=folium.Popup(f"<b>{r['Commune']}</b><br>Score : {r['Score']:.1f}/10<br>{r['Prix_m2']} €/m²<br>{r['Temps_Paris']} min de Paris", max_width=220),
        icon=folium.Icon(color=couleur(r["Score"]), icon="home"),
    ).add_to(m)
st_folium(m, use_container_width=True, height=560, returned_objects=[])
st.caption("Vert : score de 7,5 et plus · orange : de 6 à 7,5 · rouge : moins de 6.")
