import streamlit as st

def Info():
    st.title("🎮 Bienvenido al Salón de Juegos")
    st.subheader("Reserva tu experiencia de entretenimiento de forma rápida y segura")

    st.markdown("""
    Este sistema te permite reservar **computadoras, consolas y mesas de juegos**.
    Cada reserva se valida automáticamente para evitar conflictos de horarios y recursos.
    """)

    st.markdown("""
    ### ¿Cómo funciona?
    1. Selecciona el juego que deseas reservar.
    2. Elige fecha y horario.
    3. Indica número de personas y los recursos.
    4. Confirma tu reserva.
    5. Administra tus reservas desde el calendario.
    """)

    st.write("El local abre diario desde las 10:00 AM hasta las 18:00 PM")

