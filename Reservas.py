import datetime
import json as js
import streamlit as st

from Juegos import Juegos_mesa as jm, Consolas as cs, Computadora as pc
from Validaciones import Ver_hora as vh, Validar_nombre as vn,Recursos_jm as re_jm, Recursos_con as re_con, Recursos_pc as re_pc



def Reservas():
    try:
        with open("Fecha.json") as f:
            contenido = js.load(f)
    except (FileNotFoundError, js.JSONDecodeError):
        contenido = []

    if "Reservas" not in st.session_state:
        st.session_state["Reservas"] = []

    st.title("Salón de juegos")
    op = st.selectbox("¿Qué desea Jugar?",
                      ["Juegos de mesa 🎲", "Consolas 🎮", "Computadoras 💻"])
    op=str(op)
    with st.form(key="Formulario",clear_on_submit=True):
        colum1,colum2 = st.columns(2)
        with colum1:
            name = st.text_input("Introduzca un nombre:", key="Nombre_key")
            password = st.text_input("Introduzca una contraseña:", key="Contraseña_key")
            fecha = st.date_input("Digite la fecha", min_value=datetime.date.today())
            hora_inicio = st.time_input("Digite la hora de inicio")
            hora_terminar = st.time_input("Digite la hora de finalización")
            button = st.form_submit_button(label="Reservar")

        with colum2:
            cant_personas=st.number_input("Cuantas personas son:",min_value=1,max_value=10,step=1)
            if op == "Juegos de mesa 🎲":
                recursos = jm()
            elif op == "Consolas 🎮":
                recursos = cs()
            elif op == "Computadoras 💻":
                recursos = pc()

        data = {"Nombre": name, "Contraseña": password, "Cantidad de personas": cant_personas,
                "Elección": op ,"Fecha": str(fecha), "Hora de inicio": str(hora_inicio),
                "Hora de finalización": str(hora_terminar),"Recursos": recursos}



        x = vn(name,password,str(fecha))
        y = vh(str(hora_inicio), str(hora_terminar))


        if x and y:
            if op == "Juegos de mesa 🎲":
                r = re_jm(data)
            elif op == "Consolas 🎮":
                r= re_con(data)
            elif op == "Computadoras 💻":
                r = re_pc(data)
            if r:
                if button:
                    st.session_state["Reservas"].append(data)
                    contenido.append(data)
                    with open("Fecha.json","w") as f:
                        js.dump(contenido, f, indent=4)
                    st.success("Reserva guardadada correctamente")

