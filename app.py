import requests
import streamlit as st

def buscar_letra(cantor, musica):
    url = f"https://api.lyrics.ovh/v1/{cantor}/{musica}"
    response = requests.get(url)
    letra = response.json()["lyrics"] if response.status_code == 200 else ""
    return letra

st.image("https://i.imgur.com/SmktDIH.png")
st.title("Letras de músicas")

cantor = st.text_input("Digite o nome de um cantor: ", key="cantor")
musica = st.text_input("Digite o nome da música: ", key="musica") 
pesquisar = st.button("Pesquisar")

if pesquisar:
    letra = buscar_letra(cantor, musica)
    if letra:
        st.success("Encontramos a letra da sua música!")
        st.text(letra)
    else:
        st.error("Infelizmente não foi possível encontrar a letra dessa música.")