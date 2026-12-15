import streamlit as st
from core import STYLE, compute_scores, sidebar


st.markdown(STYLE, unsafe_allow_html=True)
p = sidebar()

st.markdown("<div class='hero'><h2 style='margin:0'>🏡 PapssImmo</h2>"
            "<div>Trouvez la commune d'Île-de-France qui correspond à votre budget, à votre famille et à vos priorités.</div></div>",
            unsafe_allow_html=True)

res = compute_scores(p)
c1, c2, c3 = st.columns(3)
c1.metric("Communes compatibles", f"{len(res)} / 10")
c2.metric("Meilleure correspondance", res.iloc[0]["Commune"] if len(res) else "–")
c3.metric("Score", f"{res.iloc[0]['Score']:.1f} / 10" if len(res) else "–")

if res.empty:
    st.warning("Aucune commune ne correspond : augmentez le budget ou le temps de trajet dans la barre latérale.")

st.markdown("### Comment ça marche")
a, b, c = st.columns(3)
for col, titre, txt in [
    (a, "1. Votre profil", "Budget, surface, temps de trajet et âges dans la barre latérale."),
    (b, "2. Vos priorités", "Le poids de chaque critère, ajusté selon la composition de la famille."),
    (c, "3. Le classement", "Un score sur 10 par commune, une carte et un export CSV."),
]:
    col.markdown(f"<div class='carte'><b>{titre}</b><div class='subtle'>{txt}</div></div>", unsafe_allow_html=True)

st.write("")
l1, l2 = st.columns(2)
l1.page_link("pages/2_Recommandations.py", label="Voir le classement", icon="🎯")
l2.page_link("pages/3_Carte.py", label="Voir la carte", icon="🗺️")
