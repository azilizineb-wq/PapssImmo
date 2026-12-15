# 🏡 PapssImmo

**Aide à la décision immobilière en Île-de-France** : l'application classe les communes selon votre budget, la composition de votre famille et vos priorités (transports, écoles, sécurité, nature, dynamisme, prix, calme).

![Aperçu de l'application](apercu.png)

## Ce que fait l'application

- **Profil** : budget, surface recherchée, temps de trajet maximal vers Paris, âge du couple et des enfants.
- **Priorités** : un curseur par critère pour indiquer son importance. Les pondérations sont ajustées automatiquement selon la famille (plus de poids aux écoles et à la sécurité avec de jeunes enfants, par exemple).
- **Classement** : un score sur 10 par commune compatible, le détail des notes en radar et un export CSV.
- **Carte** : les communes compatibles sur une carte interactive, colorées selon leur score.

## Méthode

1. Les communes hors budget (prix au m² × surface) ou trop éloignées de Paris sont écartées.
2. Chaque commune a une note de 0 à 10 par critère ; le prix est normalisé (le moins cher obtient 10).
3. Le score est la moyenne pondérée des notes.

## Données

Version de démonstration : 10 communes, avec des notes et des prix au m² **indicatifs** saisis à la main.
Prochaine étape : brancher des sources ouvertes (DVF pour les prix, Île-de-France Mobilités pour les transports, données de l'Éducation nationale pour les écoles).

## Lancer l'application

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Structure

| Fichier | Rôle |
|---|---|
| `streamlit_app.py` | Navigation entre les pages |
| `core.py` | Données, calcul des scores, barre latérale commune |
| `accueil.py` | Page d'accueil |
| `pages/` | Classement, carte, à propos |

## Technologies

Python · Streamlit · pandas · Plotly · Folium
