import streamlit as st
import pandas as pd
from Eliminar_evento import Eliminar


def Tabla():
    df = pd.read_json("Fecha.json")
    st.header("Calendario de reservas")
    st.dataframe(df)

    Eliminar()

