import streamlit as st
from core import STYLE, CRITERES, compute_scores, radar_fig, sidebar

st.set_page_config(page_title="PapssImmo – Classement", page_icon="🎯", layout="wide")
st.markdown(STYLE, unsafe_allow_html=True)
p = sidebar()
st.title("🎯 Classement personnalisé")

res = compute_scores(p)
if res.empty:
    st.warning("Aucune commune ne correspond à ce budget et à ce temps de trajet. Élargissez vos critères dans la barre latérale.")
    st.stop()

st.caption(f"{len(res)} commune(s) dans votre budget pour {p['surface']} m², à moins de {p['tmax']} min de Paris.")

for i, (_, r) in enumerate(res.head(3).iterrows()):
    with st.container(border=True):
        g, d = st.columns([1, 1])
        with g:
            st.subheader(f"{i + 1}. {r['Commune']} — {r['Score']:.1f}/10")
            st.image(r["Photo"], width="stretch")
            st.write(f"**{r['Prix_m2']:,} €/m²** · environ **{r['Prix_total']:,.0f} €** pour {p['surface']} m² · "
                     f"**{r['Temps_Paris']} min** de Paris".replace(",", " "))
        with d:
            st.plotly_chart(radar_fig(r), width="stretch", key=f"radar{i}")

st.markdown("### Toutes les communes compatibles")
tab = res[["Commune", "Score", "Prix_m2", "Prix_total", "Temps_Paris"] + CRITERES]
st.dataframe(tab, width="stretch", hide_index=True,
             column_config={"Score": st.column_config.ProgressColumn("Score", min_value=0, max_value=10, format="%.1f"),
                            "Prix_m2": st.column_config.NumberColumn("Prix €/m²", format="%d €"),
                            "Prix_total": st.column_config.NumberColumn("Prix estimé", format="%d €"),
                            "Temps_Paris": st.column_config.NumberColumn("Trajet (min)")})
st.download_button("📤 Télécharger le classement (CSV)", tab.to_csv(index=False, sep=";").encode("utf-8-sig"),
                   file_name="papssimmo_classement.csv", mime="text/csv")
