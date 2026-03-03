import streamlit as st
from fruit_manager import *

st.title("Dashbord de la plantation")

inventaire = ouvrir_inventaire()
prix = ouvrir_prix()
tresorerie = ouvrir_tresorerie()

st.header("Trésorerie")
st.metric(label="Trésorerie actuelle", value=f"{tresorerie} €")

st.header("Inventaire")
st.table(inventaire)