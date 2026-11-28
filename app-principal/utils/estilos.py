"""Estilos y componentes visuales (HTML + CSS) para que la app se vea cuidada."""
import streamlit as st

CSS = """
<style>
.block-container {padding-top: 2rem; max-width: 1200px;}
.hero {background: linear-gradient(120deg, #0f2a5c 0%, #1b5f8c 60%, #2a8c82 100%); color: #ffffff;
       padding: 2.2rem 2.6rem; border-radius: 18px; margin-bottom: 1.4rem; box-shadow: 0 6px 22px rgba(15,42,92,.25);}
.hero .etiqueta {letter-spacing: .16em; font-weight: 700; font-size: .78rem; opacity: .85; text-transform: uppercase;}
.hero .titulo {font-size: 2.3rem; font-weight: 800; line-height: 1.15; margin: .5rem 0 .7rem 0;}
.hero .subtitulo {font-size: 1.02rem; opacity: .93; max-width: 820px; line-height: 1.5;}
.hero .chips {margin-top: 1.1rem;}
.chip {display: inline-block; border: 1px solid rgba(255,255,255,.55); border-radius: 999px; padding: .28rem .9rem;
       margin: 0 .5rem .4rem 0; font-size: .86rem;}
.tarjeta {background: #ffffff; border-radius: 16px; padding: 1.2rem 1.4rem; box-shadow: 0 2px 12px rgba(20,30,60,.08);
          border: 1px solid #e6eaf2; height: 100%;}
.tarjeta .kicker {color: #1b5f8c; letter-spacing: .12em; font-weight: 700; font-size: .74rem; text-transform: uppercase;}
.tarjeta h3 {margin: .3rem 0 .4rem 0; color: #0f2a5c;}
.tarjeta p {color: #3b4660; margin: 0;}
.resultado {background: #ffffff; border-radius: 16px; padding: 1.4rem 1.6rem; border: 1px solid #e6eaf2;
            box-shadow: 0 2px 12px rgba(20,30,60,.08);}
.resultado .rotulo {font-size: .8rem; letter-spacing: .12em; font-weight: 700; color: #5b6579; text-transform: uppercase;}
.resultado .nivel {font-size: 2.4rem; font-weight: 800; margin: .1rem 0 .2rem 0;}
.resultado .texto {color: #3b4660;}
.barra-fila {margin: .55rem 0;}
.barra-fila .nombre {display: flex; justify-content: space-between; font-size: .92rem; color: #2a3350; margin-bottom: .2rem;}
.barra-fondo {background: #e9edf5; border-radius: 999px; height: 12px; overflow: hidden;}
.barra-relleno {height: 12px; border-radius: 999px;}
.aviso {background: #fff7e6; border-left: 6px solid #e0922f; border-radius: 10px; padding: .8rem 1rem; color: #5a4310; font-size: .92rem;}
</style>
"""


def aplicar_estilos():
    st.markdown(CSS, unsafe_allow_html=True)


def hero(etiqueta, titulo, subtitulo, chips=()):
    chips_html = "".join(f'<span class="chip">{c}</span>' for c in chips)
    st.markdown(f'<div class="hero"><div class="etiqueta">{etiqueta}</div><div class="titulo">{titulo}</div>'
                f'<div class="subtitulo">{subtitulo}</div><div class="chips">{chips_html}</div></div>', unsafe_allow_html=True)


def tarjeta(kicker, titulo, texto):
    st.markdown(f'<div class="tarjeta"><div class="kicker">{kicker}</div><h3>{titulo}</h3><p>{texto}</p></div>', unsafe_allow_html=True)


def aviso(texto):
    st.markdown(f'<div class="aviso">{texto}</div>', unsafe_allow_html=True)


def resultado_riesgo(nombre, probabilidad, color, mensaje):
    st.markdown(f'<div class="resultado" style="border-left: 8px solid {color};"><div class="rotulo">Riesgo de burnout estimado</div>'
                f'<div class="nivel" style="color: {color};">{nombre}</div>'
                f'<div class="texto">Probabilidad asignada por el modelo: <b>{probabilidad:.0%}</b>. {mensaje}</div></div>',
                unsafe_allow_html=True)


def barra_probabilidad(nombre, probabilidad, color):
    st.markdown(f'<div class="barra-fila"><div class="nombre"><span>{nombre}</span><b>{probabilidad:.1%}</b></div>'
                f'<div class="barra-fondo"><div class="barra-relleno" style="width: {probabilidad * 100:.1f}%; background: {color};"></div></div></div>',
                unsafe_allow_html=True)
