import altair as alt
import pandas as pd
import streamlit as st

# Réglages de la page
st.set_page_config(page_title="Risque fournisseurs en Occitanie", layout="wide")

# Lire les données
donnees = pd.read_excel("tableau_de_bord.xlsx", dtype={"SIREN": str})

# Titre et sources
st.title("Risque fournisseurs : les acheteurs publics d'Occitanie")
st.caption(
    "Période 2024-2026. Sources : DECP, BODACC et ratios financiers INPI/BCE (data.gouv.fr). "
    "Acheteurs ayant au moins 10 contrats. Ce sont des signaux d'alerte, pas des prévisions de défaillance."
)

# Garder les acheteurs exposés : risque élevé ou à surveiller
exposes = donnees[donnees["Risque"].isin(["Élevé", "À surveiller"])]
montant = exposes["Montant du premier fournisseur (€)"].sum() / 1_000_000

# Afficher les trois chiffres clés
col1, col2, col3 = st.columns(3)
col1.metric("Acheteurs étudiés", len(donnees))
col2.metric("Acheteurs exposés", len(exposes))
col3.metric("Montant concerné", f"{montant:.0f} M€")

# Titre du graphique, ordre et couleurs des niveaux
st.subheader("Combien d'acheteurs par niveau de risque ?")
ordre = ["Élevé", "À surveiller", "À vérifier", "Limité"]
couleurs = ["#e03531", "#f28e2b", "#bab0ac", "#86bcb6"]

# Compter les acheteurs de chaque niveau
niveaux = donnees["Risque"].value_counts().reindex(ordre).reset_index()
niveaux.columns = ["Risque", "Acheteurs"]

# Dessiner les barres et écrire les nombres au bout
barres = alt.Chart(niveaux).mark_bar().encode(
    x=alt.X("Acheteurs", title="Nombre d'acheteurs"),
    y=alt.Y("Risque", sort=ordre, title=None),
    color=alt.Color("Risque", scale=alt.Scale(domain=ordre, range=couleurs), legend=None),
)
nombres = barres.mark_text(align="left", dx=5).encode(text="Acheteurs", color=alt.value("#888888"))
st.altair_chart(barres + nombres)

# Créer les deux filtres
st.subheader("Quels acheteurs sont concernés ?")
choix = st.multiselect("Niveaux de risque à afficher", ordre, default=["Élevé", "À surveiller"])
part_min = st.slider("Part minimale du premier fournisseur (%)", 0, 100, 25)

# Garder les acheteurs qui respectent les deux filtres
liste = donnees[donnees["Risque"].isin(choix) & (donnees["Part du premier fournisseur (%)"] >= part_min)]
st.write(f"**{len(liste)} acheteurs** correspondent à ces choix.")

# Afficher la liste
colonnes = ["Acheteur", "Premier fournisseur", "Part du premier fournisseur (%)", "Fragilité", "Risque"]
st.dataframe(liste[colonnes], hide_index=True)

# Choisir un acheteur (le SIREN évite de confondre deux noms identiques)
st.subheader("La fiche d'un acheteur")
noms = donnees["Acheteur"] + " (" + donnees["SIREN"] + ")"
nom = st.selectbox("Choisir ou taper un nom", noms.sort_values())
fiche = donnees[noms == nom].iloc[0]

# Afficher les chiffres de cet acheteur
col1, col2, col3 = st.columns(3)
col1.metric("Risque", fiche["Risque"])
col2.metric("Part du premier fournisseur", f"{fiche['Part du premier fournisseur (%)']:.1f} %".replace(".", ","))
col3.metric("Nombre de contrats", fiche["Nombre de contrats"])

# Afficher la situation de son premier fournisseur
st.write(f"**Premier fournisseur :** {fiche['Premier fournisseur']}")
st.write(f"**Situation judiciaire :** {fiche['Situation judiciaire']}")
st.write(f"**Finances :** {fiche['Finances']}")

