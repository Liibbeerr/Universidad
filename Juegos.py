import streamlit as st
import json as js

def Juegos_mesa():
    menu_mesas=["Mesa para 4","Mesa para 6","Mesa de dominó (capacidad 4 personas)","Mesa de Ajedrez (capacidad 2 personas)"]
    menu_juegos=["Dungeons & Dragons","Monopoly","Uno","Ajedrez","Parchís","Rummikub","Dominó"]
    menu_instructor=["Ninguno","Diego (Dungeon Master)","Fiallo (Instructor)","Maria (Instructor)"]
    mesa=st.selectbox("Que mesa desea reservar:",menu_mesas)
    juego= st.selectbox("Que juego desea reservar: ",menu_juegos)
    instructor = st.selectbox("Desea reservar algún instructor:", menu_instructor)
    data= {"Juego":juego,"Mesa":mesa,"Instructor":instructor}
    return data

def Consolas():
    menu_consola=["Xbox Series X","PlayStation 5"]
    menu_mesas=["Sofa (capacidad 4 personas)","Sofa (capacidad 6 personas)","Sillas normales"]
    #exclusivos de xbox: halo, forza horizon 5, gear 5, state of decay
    #exclusivos de play: the latofa, bloodborne, gran turismo 7,ghost of tsushima
    #en las dos:fifa, elden ring , cyberpunk 2077, duty
    menu_juegos=["Halo Infinite","Forza Horizon 5","Gear 5","State of Decay 2","The last of us I",
                 "Bloodborne","Gran Turismo 7","Ghost of tsushima","EA Sport FC25","Elden Ring",
                 "Cyberpunk 2077","Mortal Kombat 1","Call of Duty:Modern Warfare III"]

    consola = st.selectbox("Que consola desea reservar", menu_consola)
    juego = st.multiselect("Que juego desea reservar:", menu_juegos)
    mesa = st.selectbox("Que mesa desea reservar:", menu_mesas)
    cant_mando = st.number_input("Cuantos mandos desea reservar: ",min_value=1,max_value=10,step=1)

    data= {"Consola":consola,"Juego":juego,"Mesa":mesa,"Cantidad de mandos":cant_mando}
    return data


def Computadora():
    menu_pc=["Computadora 1 (Gama alta)","Computadora 2 (Gama alta)","Computadora 3 (Gama alta)","Computadora 4 (Gama alta)","Computadora 5 (Gama media)",
             "Computadora 6 (Gama media)","Computadora 7 (Gama media)","Computadora 8 (Gama media)","Computadora 9 (Gama baja)","Computadora 10 (Gama baja)"]

    # Gama Alta: Valorant, Counter-Strike 2, Call of Duty: Warzone, Apex Legends
    # Gama Media: Dota, Lol, Terraria, Overwatch 2
    # Gama Baja: Minecraft, Among Us, Stardew Valley, Team Fortress 2

    menu_juegos=["Valorant","Counter-Strike 2","Call of Duty: Warzone","Apex Legends","Dota",
                 "League of Legends","Terraria","Overwatch 2","Minecraft","Among Us","Stardew Valley","Team Fortress 2"]

    cant_pc=st.number_input("Cuantas computadoras desea reservar:",min_value=1,max_value=10,step=1) #revisar
    pc = st.multiselect("Que pc quieres:",menu_pc)
    juegos=st.multiselect("Que juegos va a jugar:",menu_juegos)
    data = {"Computadora": pc,"Cantidad de computadoras": cant_pc,"Juego": juegos}
    return data






