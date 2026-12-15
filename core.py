"""Données, calcul des scores et barre latérale partagés par toutes les pages."""
import pandas as pd
import plotly.express as px
import streamlit as st

# ---------- DONNÉES ----------
# Notes de 0 à 10 et prix au m² indicatifs, saisis à la main pour la démonstration.
# Elles ne proviennent pas d'une source officielle (voir la page « À propos »).
data = [
    ["Asnières-sur-Seine", 6400, 9, 8, 7, 6, 8, 6, 20, 48.91, 2.28, "https://upload.wikimedia.org/wikipedia/commons/5/5b/Mairie_d%27Asni%C3%A8res-sur-Seine_02.jpg"],
    ["Boulogne-Billancourt", 8900, 10, 9, 8, 7, 9, 5, 15, 48.84, 2.24, "https://upload.wikimedia.org/wikipedia/commons/4/44/Boulogne-Billancourt_-_H%C3%B4tel_de_ville_1.jpg"],
    ["Nogent-sur-Marne", 5800, 8, 9, 8, 8, 7, 6, 30, 48.83, 2.47, "https://upload.wikimedia.org/wikipedia/commons/0/09/Mairie_de_Nogent-sur-Marne.jpg"],
    ["Noisy-le-Grand", 4000, 7, 7, 6, 7, 8, 7, 35, 48.84, 2.55, "https://upload.wikimedia.org/wikipedia/commons/7/70/Mairie_de_Noisy-le-Grand.jpg"],
    ["Clichy", 6800, 9, 7, 6, 5, 8, 5, 20, 48.90, 2.31, "https://upload.wikimedia.org/wikipedia/commons/e/e7/Mairie_de_Clichy_%28Hauts-de-Seine%29.jpg"],
    ["Saint-Germain-en-Laye", 7200, 8, 9, 9, 9, 8, 8, 40, 48.90, 2.09, "https://upload.wikimedia.org/wikipedia/commons/a/a8/Saint-Germain-en-Laye_mairie.jpg"],
    ["Levallois-Perret", 9600, 10, 9, 7, 8, 9, 5, 15, 48.90, 2.28, "https://upload.wikimedia.org/wikipedia/commons/0/00/H%C3%B4tel_de_ville_de_Levallois-Perret_03.jpg"],
    ["Suresnes", 7300, 9, 8, 8, 8, 8, 6, 25, 48.87, 2.22, "https://upload.wikimedia.org/wikipedia/commons/f/f8/Mairie_de_Suresnes_2.jpg"],
    ["Maisons-Alfort", 5600, 8, 8, 8, 8, 7, 6, 30, 48.80, 2.44, "https://upload.wikimedia.org/wikipedia/commons/f/f9/Mairie_de_Maisons-Alfort_2019.jpg"],
    ["Versailles", 8200, 7, 9,10, 9, 7, 7, 45, 48.80, 2.13, "https://upload.wikimedia.org/wikipedia/commons/7/7e/H%C3%B4tel_de_Ville_de_Versailles.jpg"],
]
COLS = ["Commune", "Prix_m2", "Transports", "Écoles", "Sécurité", "Nature",
        "Dynamisme", "Bruit", "Temps_Paris", "Lat", "Lon", "Photo"]
DF = pd.DataFrame(data, columns=COLS)

CRITERES = ["Transports", "Écoles", "Sécurité", "Nature", "Dynamisme", "Prix abordable", "Calme"]

DEFAUTS = {"budget": 600_000, "surface": 80, "tmax": 45, "age_cpl": 32, "age_enf": 5,
           "w_trans": 0.25, "w_ecole": 0.20, "w_sec": 0.15, "w_nat": 0.10,
           "w_prix": 0.15, "w_dyn": 0.10, "w_bruit": 0.05}


# ---------- CALCULS ----------
def _scale01(s: pd.Series) -> pd.Series:
    if s.max() == s.min():
        return pd.Series(0.5, index=s.index)
    return (s - s.min()) / (s.max() - s.min())


def ponderations(p: dict) -> dict:
    """Pondérations choisies, ajustées selon l'âge du couple et des enfants."""
    w = {k[2:]: p[k] for k in p if k.startswith("w_")}
    if p["age_enf"] < 10:
        w["ecole"] += 0.10; w["sec"] += 0.05
    elif p["age_enf"] < 16:
        w["trans"] += 0.10; w["dyn"] += 0.05
    if p["age_cpl"] < 35:
        w["dyn"] += 0.10
    elif p["age_cpl"] > 45:
        w["nat"] += 0.10; w["bruit"] += 0.05
    return w


def compute_scores(p: dict) -> pd.DataFrame:
    X = DF.copy()
    X["Prix_total"] = X["Prix_m2"] * p["surface"]
    X["Prix abordable"] = (1 - _scale01(X["Prix_m2"])) * 10
    X["Calme"] = (10 - X["Bruit"]).clip(0, 10)
    X = X[(X["Prix_total"] <= p["budget"]) & (X["Temps_Paris"] <= p["tmax"])].copy()
    if X.empty:
        return X
    w = ponderations(p)
    denom = sum(w.values()) or 1.0
    X["Score"] = (X["Transports"] * w["trans"] + X["Écoles"] * w["ecole"] + X["Sécurité"] * w["sec"]
                  + X["Nature"] * w["nat"] + X["Dynamisme"] * w["dyn"]
                  + X["Prix abordable"] * w["prix"] + X["Calme"] * w["bruit"]) / denom
    X["Score"] = X["Score"].round(1).clip(0, 10)
    return X.sort_values("Score", ascending=False).reset_index(drop=True)


def radar_fig(row: pd.Series):
    d = pd.DataFrame({"Critère": CRITERES, "Note": [row[c] for c in CRITERES]})
    fig = px.line_polar(d, r="Note", theta="Critère", line_close=True, range_r=[0, 10])
    fig.update_traces(fill="toself")
    fig.update_layout(margin=dict(l=30, r=30, t=30, b=30), height=320)
    return fig


# ---------- BARRE LATÉRALE ----------
def _garder(k):
    st.session_state["_" + k] = st.session_state[k]


def _widget(fn, label, k, *args, **kw):
    """Widget dont la valeur est conservée d'une page à l'autre."""
    st.session_state.setdefault("_" + k, DEFAUTS[k])
    return fn(label, *args, value=st.session_state["_" + k], key=k, on_change=_garder, args=(k,), **kw)


def sidebar() -> dict:
    with st.sidebar:
        st.markdown("### 🏡 PapssImmo")
        st.caption("Votre profil et vos critères")
        _widget(st.number_input, "💰 Budget (€)", "budget", 200_000, 1_500_000, step=50_000)
        _widget(st.number_input, "📐 Surface (m²)", "surface", 40, 150)
        _widget(st.slider, "⏱️ Temps max vers Paris (min)", "tmax", 10, 90)
        _widget(st.slider, "👫 Âge du couple", "age_cpl", 25, 60)
        _widget(st.slider, "👧👦 Âge des enfants", "age_enf", 0, 18)
        st.markdown("##### Importance de chaque critère")
        for k, lab in [("w_trans", "🚇 Transports"), ("w_ecole", "🏫 Écoles"), ("w_sec", "🛡️ Sécurité"),
                       ("w_nat", "🌳 Nature"), ("w_prix", "💶 Prix abordable"), ("w_dyn", "🔥 Dynamisme"),
                       ("w_bruit", "🔇 Calme")]:
            _widget(st.slider, lab, k, 0.0, 1.0)
    return {k: st.session_state["_" + k] for k in DEFAUTS}


STYLE = """<style>
  #MainMenu, footer {visibility:hidden;}
  .block-container {max-width: 1180px; padding-top: 1.2rem;}
  .hero {background: linear-gradient(90deg, rgba(14,165,233,.15), rgba(16,185,129,.10));
         border: 1px solid rgba(255,255,255,.12); border-radius: 18px; padding: 18px 20px; margin-bottom: 14px;}
  .carte {border-radius:16px; padding:14px 16px; border:1px solid rgba(255,255,255,.12);}
  .subtle {opacity:.75}
</style>"""
