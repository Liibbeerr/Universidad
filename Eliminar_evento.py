import streamlit as st
import json as js

def Eliminar():
    try:
        with open("Fecha.json") as f:
            data = js.load(f)
    except (FileNotFoundError, js.JSONDecodeError):
        data = []

    if data == []:
        st.info("No hay ninguna reserva")

    name = st.text_input("La reserva a nombre de quien esta:")
    password = st.text_input("Digite la contraseña de la reserva")
    verificar = st.text_input("Digite la contraseña del local")

    password_local = "1234"

    button = st.button("Eliminar")

    if button:
        if not name or not password or not verificar:
            st.warning("Debe completar todos los campos")
            return False

        if verificar != password_local:
            st.error("Contraseña del local incorrecta")
            return False

        else:
            value = False
            for i in data:
                if name == i["Nombre"]:
                    value = True
                    if password == i["Contraseña"]:
                        data.remove(i)
                        with open("Fecha.json", "w", encoding="utf-8") as f:
                            js.dump(data, f, ensure_ascii=False, indent=4)
                            st.success("Reserva eliminada correctamente")
                            st.session_state["data"] = data
                            st.success("Reserva eliminada correctamente")
                            return True
                    else:
                        st.error("Contraseña del usuario incorrecta")
                        return False

            if not value:
                st.warning("No se encuentra ninguna reserva con ese nombre")
                return False
