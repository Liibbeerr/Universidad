import streamlit as st
import json as js

def Validar_nombre(name,password,fecha):
    try:
        with open("Fecha.json",encoding="utf-8") as f:
            data = js.load(f)
    except (FileNotFoundError, js.JSONDecodeError):
        data = []

    for i in data:
        if fecha == i["Fecha"]:
            if name == i["Nombre"]:
                st.warning("Ya hay una reserva con ese nombre el mismo dia")
                return False

    if name == "":
        st.warning("Digite un nombre para la reserva")
        return False
    if password == "":
        st.warning("Digite un contraseña para la reserva")
        return False
    elif len(password) <4:
        st.warning("Digite una contraseña de no menos de 4 caracteres")
        return False
    return True

#El local abre a las 10 y cierra a las 6=18:00
#minimo solo se puede
def Ver_hora(h1,h2):
    hora_h1 = int(h1[:2])
    minutos_h1 = int(h1[3:5])
    segundos_h1 = int(h1[6:])

    hora_h2 = int(h2[:2])
    minutos_h2 = int(h2[3:5])
    segundos_h2 = int(h2[6:])

    if hora_h1 == hora_h2 and minutos_h1 == minutos_h2 and segundos_h1 == segundos_h2:
        st.error("La hora de inicio no puede ser la misma de la hora de finalización")
        return False
    elif (hora_h2 >18 or (hora_h2 == 18 and minutos_h2 > 0)):
        st.error("Digite una hora antes de las 18:00")
        return False
    elif hora_h1 <10 or hora_h2 <10:
        st.error("Digite una hora después de las 10:00")
        return False
    elif hora_h1 > hora_h2 :
        st.error("La hora de inicio es mayor a la hora de finalización")
        return False
    total_segundos_h1 = hora_h1 * 3600 + minutos_h1 * 60 + segundos_h1
    total_segundos_h2 = hora_h2 * 3600 + minutos_h2 * 60 + segundos_h2
    if total_segundos_h2 - total_segundos_h1 < 3600:
        st.error("Solo se admiten reservas de al menos 1 hora")
        return False
    else:
        st.success(f"Hora valida, inicio: {h1}, finalización {h2}")
        return True

def Recursos_jm(dt):
        try:
            with open("Fecha.json", encoding="utf-8") as f:
                data = js.load(f)
        except (FileNotFoundError, js.JSONDecodeError):
            data = []

        elec = dt["Elección"]
        fecha = dt["Fecha"]
        h1 = dt["Hora de inicio"]
        hora_h1 = int(h1[:2])
        h2 = dt["Hora de finalización"]
        hora_h2 = int(h2[:2])
        juego = dt["Recursos"]["Juego"]
        mesa = dt["Recursos"]["Mesa"]
        instructor = dt["Recursos"]["Instructor"]
        cant_pers = dt["Cantidad de personas"]

        for i in data:
            if fecha == i["Fecha"]:
                h1 = i["Hora de inicio"]
                hora_j1 = int(h1[:2])
                h2 = i["Hora de finalización"]
                hora_j2 = int(h2[:2])
                if hora_j1 <= hora_h1 and hora_j2 >= hora_h2:
                    if elec == i["Elección"]:
                        if mesa == i["Recursos"]["Mesa"] or juego == i["Recursos"]["Juego"]:
                            st.warning("El recurso esta en uso")
                            return False

        if juego == "Dungeons & Dragons":
            if cant_pers < 3:
                st.warning("Para jugar D&D tiene que haber un mínimo de 3 personas")
                return False
            if instructor != "Diego (Dungeon Master)":
                st.warning("Para jugar D&D el DM solo puede ser diego ")
                return False
            if mesa != "Mesa para 6":
                st.warning("D&D solo se puede jugar en la mesa para 6 personas")
                return False

        if juego != "Dungeons & Dragons":
            if cant_pers < 2:
                st.warning(f"Debe de haber un mínimo de 2 personas para jugar {juego}")
            if instructor == "Diego (Dungeon Master)":
                st.warning("Diego solo puede ser el DM de D&D")
                return False

        if mesa == "Mesa de dominó (capacidad 4 personas)":
            if juego != "Dominó":
                st.warning("La mesa de dominó solo es para jugar dominó")
                return False
            if cant_pers > 4:
                st.warning("Esta mesa solo tiene capacidad de 4 personas")
                return False

        if mesa == "Mesa de Ajedrez (capacidad 2 personas)":
            if juego != "Ajedrez":
                st.warning("La mesa de Ajedrez solo es para jugar Ajedrez")
                return False
            if cant_pers != 2:
                st.warning("Esta mesa solo tiene capacidad de 2 personas")
                return False

        if mesa == "Mesa para 4" and cant_pers > 4:
            st.warning("Esta mesa solo tiene capacidad de 4 personas")
            return False

        if mesa == "Mesa para 6" and cant_pers > 6:
            st.warning("Esta mesa solo tiene capacidad de 6 personas")
            return False

        st.success(f"Reserva válida: {juego} en {mesa} con {instructor}")
        return True

def Recursos_con(dt):
    try:
        with open("Fecha.json", encoding="utf-8") as f:
            data = js.load(f)
    except (FileNotFoundError, js.JSONDecodeError):
        data = []

    elec = dt["Elección"]
    fecha = dt["Fecha"]
    h1 = dt["Hora de inicio"]
    hora_h1 = int(h1[:2])
    h2 = dt["Hora de finalización"]
    hora_h2 = int(h2[:2])

    consola = dt["Recursos"]["Consola"]
    mesa = dt["Recursos"]["Mesa"]
    cant_mando = dt["Recursos"]["Cantidad de mandos"]
    juego = dt["Recursos"]["Juego"]
    cant_pers = dt["Cantidad de personas"]

    for i in data:
        if fecha == i["Fecha"]:
            h1 = i["Hora de inicio"]
            hora_j1 = int(h1[:2])
            h2 = i["Hora de finalización"]
            hora_j2 = int(h2[:2])
            if hora_j1 <= hora_h1 and hora_j2 >= hora_h2:
                if elec == i["Elección"]:
                    if mesa == i["Recursos"]["Mesa"] or consola == i["Recursos"]["Consola"]:
                        st.warning("El recurso esta en uso")
                        return False

    xbox = ["Halo Infinite", "Forza Horizon 5", "Gear 5", "State of Decay 2"]
    play = ["The last of us I", "Bloodborne", "Gran Turismo 7", "Ghost of tsushima"]
    # multiplataforma = ["EA Sport FC25","Elden Ring","Cyberpunk 2077","Mortal Kombat 1","Call of Duty:Modern Warfare III"]

    for i in juego:
        if consola == "Xbox Series X":
            if i in play:
                st.warning(f"Quite {i} de la lista ya que es exclusivo de Play")
                return False

        if consola == "PlayStation 5":
            if i in xbox:
                st.warning(f"Quite {i} de la lista ya que es exclusivo de Xbox")
                return False

    if cant_mando > 4:
        st.warning("Solo tenemos 4 mandos por consola")
        return False

    if mesa == "Sofa (capacidad 4 personas)" and cant_pers > 4:
        st.warning("Este sofa solo tiene capacidad para 4 personas")
        return False

    if mesa == "Sofa (capacidad 6 personas)" and cant_pers > 6:
        st.warning("Este sofa solo tiene capacidad para 6 personas")
        return False

    if mesa == "Sillas normales" and cant_pers > 4:
        st.warning("Solo podemos repartir 4 sillas por consola")
        return False

    if cant_pers < cant_mando:
        st.warning("Reserve una cantidad de mandos menor o igual que la cantidad de personas")
        return False

    st.success(f"Reserva válida: {consola} en {mesa} con {juego}")
    return True

def Recursos_pc(dt):
    try:
        with open("Fecha.json", encoding="utf-8") as f:
            data = js.load(f)
    except (FileNotFoundError, js.JSONDecodeError):
        data = []

    elec = dt["Elección"]
    fecha = dt["Fecha"]
    h1 = dt["Hora de inicio"]
    hora_h1 = int(h1[:2])
    h2 = dt["Hora de finalización"]
    hora_h2 = int(h2[:2])

    pc = dt["Recursos"]["Computadora"]
    cant_pc = dt["Recursos"]["Cantidad de computadoras"]
    juego = dt["Recursos"]["Juego"]
    cant_pers = dt["Cantidad de personas"]

    for i in data:
        if fecha == i["Fecha"]:
            h1 = i["Hora de inicio"]
            hora_j1 = int(h1[:2])
            h2 = i["Hora de finalización"]
            hora_j2 = int(h2[:2])
            if hora_j1 <= hora_h1 and hora_j2 >= hora_h2:
                if elec == i["Elección"]:
                    for j in pc:
                        if j == i["Recursos"]["Computadora"]:
                            st.warning(f"La computadura {j} ya esta en uso ")
                            return False

    pc_gama_alta = ["Computadora 1 (Gama alta)", "Computadora 2 (Gama alta)", "Computadora 3 (Gama alta)",
                    "Computadora 4 (Gama alta)"]
    pc_gama_media = ["Computadora 5 (Gama media)", "Computadora 6 (Gama media)", "Computadora 7 (Gama media)",
                     "Computadora 8 (Gama media)"]
    pc_gama_baja = ["Computadora 9 (Gama baja)","Computadora 10 (Gama baja)"]

    juego_gama_alta = ["Valorant", "Counter-Strike 2", "Call of Duty: Warzone", "Apex Legends"]
    juego_gama_media = ["Dota", "League of Legends", "Terraria", "Overwatch 2"]
    juego_gama_baja=["Minecraft", "Among Us", "Stardew Valley", "Team Fortress 2"]

    for i in juego:
        compatible = False
        for j in pc:
            if i in juego_gama_alta and j in pc_gama_alta:
                compatible = True
                break
            if i in juego_gama_media and j in (pc_gama_alta + pc_gama_media):
                compatible = True
                break
            if i in juego_gama_baja and j in (pc_gama_baja + pc_gama_alta + pc_gama_media):
                compatible = True
                break

        if not compatible:
            st.warning(f"El juego {i} no es compatible con ninguna computadora")
            return False

    if cant_pers != cant_pc:
        st.warning("No puede haber más de una persona por computadora")
        return False

    st.success("Reserva válida")
    return True
