import streamlit as st
import json as js
from Reservas import Reservas
from Calendario import Tabla
from Inicio import Info

st.set_page_config(page_title="Sala de juegos",layout="wide")

try:
    with open("Fecha.json") as f:
        data = js.load(f)
except (FileNotFoundError, js.JSONDecodeError):
    data = []

def main():

    election =st.sidebar.selectbox("Menú", ["Inicio","Reservar","Calendario"])

    if election == "Inicio":
        Info()
    elif election == "Reservar":
        Reservas()
    elif election == "Calendario":
        Tabla()


main()