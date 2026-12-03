"""Cierre: gracias y turno de preguntas, con el mismo estilo que la portada."""
import base64
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Gracias", page_icon="🔷", layout="wide")

CARPETA_IMG = Path(__file__).resolve().parent.parent / "imagenes"


def imagen(nombre):
    """La imagen de la portada como data URI (jpg o png), o None si no está."""
    for ext, mime in ((".jpg", "image/jpeg"), (".jpeg", "image/jpeg"), (".png", "image/png")):
        ruta = CARPETA_IMG / f"{nombre}{ext}"
        if ruta.exists():
            return f"data:{mime};base64," + base64.b64encode(ruta.read_bytes()).decode()
    return None


foto = imagen("portada")
bloque_foto = (f'<img src="{foto}" alt="Panel de datos" style="width:100%; height:240px; object-fit:cover; '
               'border-radius:8px; margin:0; opacity:0.9">' if foto else "")

st.markdown(f"""
<div style="background:#14213D; border-radius:10px; padding:80px 96px 44px; color:#F7F6F2; min-height:82vh;
            display:flex; flex-direction:column; justify-content:space-between; gap:48px">
  <div>
  <p style="margin:0; font-size:0.95rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase;
            color:#F2994A">Proyecto final · Data Analytics</p>
  <p style="margin:28px 0 0; font-family:'Space Grotesk', Arial, sans-serif; font-size:5.5rem; font-weight:700;
            line-height:1; color:#F7F6F2">Gracias</p>
  <p style="margin:32px 0 0; font-family:'Space Grotesk', Arial, sans-serif; font-size:2.6rem; font-weight:600;
            line-height:1.1; color:#F2994A">¿Preguntas?</p>
  </div>
  {bloque_foto}
  <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-top:0; gap:24px;
              flex-wrap:wrap">
    <p style="margin:0; font-size:1.3rem; font-weight:700; color:#F7F6F2">Jessica Beltran Rodriguez</p>
    <p style="margin:0; font-size:1rem; font-weight:700; letter-spacing:0.06em; color:#F7F6F2">
      IT ACADEMY &nbsp;·&nbsp; DATA ANALYTICS &nbsp;·&nbsp; PROYECTO FINAL</p>
  </div>
  <p style="margin:-32px 0 0; font-size:0.75rem; color:#8B96AB">Imagen: Chanikarn Thongsupa / rawpixel.com</p>
</div>
""", unsafe_allow_html=True)

MOSTRAR_NOTAS = False   # True para volver a ver las notas del orador · guion
if MOSTRAR_NOTAS:
    with st.expander("Notas del orador · guion"):
        st.markdown("**⏱ 0:10** · fin, **minuto 19:00** (te queda 1 minuto de margen)\n\n"
                    "Muchas gracias por vuestra atención. Quedo a vuestra disposición para las preguntas.")
