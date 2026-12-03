"""Presentación: la historia del proyecto en 7 diapositivas (las 6 de Slides + el gráfico de quién usa la electrónica).

Se coloca en la carpeta `pages` y aparece la primera del menú.
Las diapositivas se dibujan con el mismo diseño de Slides (1920 x 1080) y se escalan
al tamaño de la ventana. No lee ningún dato ni toca los demás ficheros de la app.

Imágenes opcionales: si existe la carpeta `imagenes` junto a `Resumen.py` con estos
ficheros, se usan; si no, se muestran iconos.
    portada.png  ·  movil.png  ·  portatil.png  ·  coche.png  ·  robot.png  ·  lavadora.png  ·  avion.png
(también valen en .jpg)
"""
import base64
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components

from utils import AZUL_MEDIO, COLORES_REGION, GRIS_AZUL, NARANJA, NARANJA_OSCURO, expedicion_chips, fmt, leer, nivel_hhi, origen_chips

st.set_page_config(page_title="Presentación", page_icon="🔷", layout="wide")

CARPETA_IMG = Path(__file__).resolve().parent.parent / "imagenes"


def imagen(nombre):
    """Devuelve la imagen como data URI si existe (png o jpg); si no, None."""
    for ext, mime in ((".png", "image/png"), (".jpg", "image/jpeg"), (".jpeg", "image/jpeg")):
        ruta = CARPETA_IMG / f"{nombre}{ext}"
        if ruta.exists():
            return f"data:{mime};base64," + base64.b64encode(ruta.read_bytes()).decode()
    return None


# ---------------------------------------------------------------------------
# Estilo: el mismo de la presentación de Slides (deck.css)
# ---------------------------------------------------------------------------
CSS = r"""
section { font-family: 'Inter', Arial, sans-serif; padding: 128px; box-sizing: border-box; display: flex; flex-direction: column; }
section.with-footer { padding: 128px 128px 160px; }
.dark { background: #14213D; color: #F7F6F2; }
.light { background: #F7F6F2; color: #14213D; }
.tone { background: #E9E6DD; color: #14213D; }
.accent { background: #F2994A; color: #14213D; }
h1, h2, h3 { font-family: 'Space Grotesk', Arial, sans-serif; margin: 0; }
h2 { font-size: 56px; line-height: 1.1; font-weight: 700; }
h3 { font-size: 32px; line-height: 1.15; font-weight: 600; }
.eyebrow { font-size: 24px; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: #B4530F; margin: 0 0 24px; }
.dark .eyebrow { color: #F2994A; }
.accent .eyebrow { color: #14213D; }
.lead { font-size: 32px; line-height: 1.35; color: #3D4A63; margin: 24px 0 0; }
.source { position: absolute; left: 128px; bottom: 64px; width: 1664px; font-size: 24px; line-height: 1.2; margin: 0; color: #5B6478; }
.dark .source { color: #AEB8CC; }
@keyframes rise { from { opacity: 0; transform: translateY(24px); } }

.stats { display: flex; gap: 32px; margin-top: auto; }
.stat { flex: 1; background: #1F2E50; border-top: 6px solid #F2994A; border-radius: 8px; padding: 32px; animation: rise 0.6s ease-out both; }
.stat:nth-child(2) { animation-delay: 0.15s; }
.stat:nth-child(3) { animation-delay: 0.3s; }
.stat .num { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 96px; font-weight: 700; line-height: 1; margin: 0; color: #F7F6F2; }
.stat .txt { font-size: 24px; line-height: 1.4; margin: 16px 0 0; color: #C9D1E0; }

.products { display: flex; gap: 20px; margin-top: 48px; }
.prod { flex: 1; display: flex; flex-direction: column; animation: rise 0.6s ease-out both; }
.prod:nth-child(2) { animation-delay: 0.1s; }
.prod:nth-child(3) { animation-delay: 0.2s; }
.prod:nth-child(4) { animation-delay: 0.3s; }
.prod:nth-child(5) { animation-delay: 0.4s; }
.prod:nth-child(6) { animation-delay: 0.5s; }
.prod img { width: 260px; height: 220px; object-fit: cover; border-radius: 8px; background: #E9E6DD; }
.prod .icon { width: 260px; height: 220px; border-radius: 8px; background: #E9E6DD; display: flex; align-items: center; justify-content: center; font-size: 120px; line-height: 1; }
.prod .name { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 600; line-height: 1.15; margin: 12px 0 0; color: #14213D; }
.prod .sector { font-size: 24px; line-height: 1.3; margin: 4px 0 0; color: #5B6478; }
.callout { margin-top: auto; background: #14213D; color: #F7F6F2; border-radius: 8px; padding: 28px 32px; font-size: 32px; line-height: 1.35; }
.callout b { color: #F2994A; }

.steps { display: flex; flex-direction: column; gap: 24px; margin-top: 48px; }
.step { display: flex; gap: 32px; align-items: flex-start; border-top: 2px solid #14213D; padding-top: 24px; animation: rise 0.6s ease-out both; }
.step:nth-child(2) { animation-delay: 0.15s; }
.step:nth-child(3) { animation-delay: 0.3s; }
.step .n { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 96px; font-weight: 700; line-height: 1; width: 150px; margin: 0; color: #14213D; flex: 0 0 auto; }
.step .q { font-size: 24px; line-height: 1.4; margin: 8px 0 0; color: #2A3550; }
.preguntas .steps { gap: 40px; margin-top: 72px; }
.preguntas .step { align-items: center; padding-top: 32px; }
.preguntas .step h3 { font-size: 56px; line-height: 1.15; margin: 0; }  /* TAMAÑO DE LAS PREGUNTAS */

.tools { display: flex; flex-wrap: wrap; gap: 16px; align-items: center; margin-top: auto; }
.tools .label { font-size: 24px; font-weight: 600; color: #14213D; margin: 0 8px 0 0; }
.tag { font-size: 24px; line-height: 1.2; padding: 8px 20px; border-radius: 999px; background: #14213D; color: #F7F6F2; margin: 0; }

.impacto h2 { font-size: 64px; line-height: 1.1; color: #F7F6F2; }
.impacto h2 b { color: #F2994A; font-weight: 700; }
.impacto .stats { margin-top: 40px; gap: 24px; }
.impacto .stat { padding: 28px; }
.impacto .stat .num { font-size: 76px; }
.impacto .stat.asia { background: #F2994A; border-top-color: #F7F6F2; }
.impacto .stat.asia .num, .impacto .stat.asia .txt { color: #14213D; }
.jit h2 { margin-bottom: 0; }
.jit-g { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 40px; }
.jit-c { background: #FFFFFF; border-radius: 12px; padding: 28px 32px; border-top: 8px solid #9AA5B8; display: flex; flex-direction: column; gap: 18px; }
.jit-c.bien { border-top-color: #F2994A; }
.jit-t { font-size: 30px; font-weight: 700; color: #14213D; margin: 0; }
.cad { display: flex; align-items: center; gap: 10px; }
.cad span { flex: 1; background: #F1EFE9; border-radius: 8px; padding: 14px 12px; text-align: center; font-size: 24px; font-weight: 600; color: #14213D; line-height: 1.25; }
.cad small { font-size: 19px; font-weight: 400; color: #5B6478; }
.cad i { font-style: normal; font-size: 34px; color: #9AA5B8; }
.cad i.rota { color: #C0392B; font-weight: 800; font-size: 40px; }
.cad span.fin { background: #E4E1D8; }
.cad span.fin.ok { background: #FBE3CC; }
.jit-r { font-size: 26px; color: #3D4A63; margin: 0; }
.jit-r b { color: #14213D; }
.jit-dato { background: #14213D; border-radius: 10px; padding: 20px 24px; }
.jit-dato.ok { background: #F2994A; }
.jit-dato .num { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 56px; font-weight: 700; color: #F7F6F2; margin: 0; line-height: 1; }
.jit-dato .txt { font-size: 22px; line-height: 1.4; color: #C9D1E0; margin: 10px 0 0; }
.jit-dato.ok .num, .jit-dato.ok .txt { color: #14213D; }
.jit-q { font-size: 28px; color: #14213D; margin: 28px 0 0; text-align: center; }
.jit-q b { color: #B4530F; }
.crisis2 { padding-top: 104px; }
.crisis2 .lead { margin-top: 16px; }
.crisis2 .clips { margin-top: 32px; }
.crisis2 .clip .hl { font-size: 30px; }
.crisis2 .stats { margin-top: 28px; }
.crisis2 .stat { padding: 22px 26px; }
.crisis2 .stat .num { font-size: 62px; }
.crisis2 .stat .txt { margin-top: 10px; }
.clips { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; margin-top: 48px; }
.clip { background: #F7F6F2; border-radius: 8px; padding: 24px 32px; animation: rise 0.6s ease-out both; animation-delay: 0.5s; }
.clip:nth-child(2) { animation-delay: 0.65s; }
.clip:nth-child(3) { animation-delay: 0.8s; }
.clip .src { font-size: 24px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #B4530F; margin: 0; }
.clip .hl { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 600; line-height: 1.3; margin: 12px 0 0; color: #14213D; }
.clip .hl a { color: #14213D; text-decoration: none; }
.clip.now { background: #F2994A; }
.clip.now .src { color: #14213D; }

.dm h2 { margin-bottom: 0; }
.srcs { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; margin-top: 32px; }
.srcs .s { background: #14213D; border-radius: 8px; padding: 16px 24px; }
.srcs .s p { font-size: 24px; line-height: 1.3; margin: 0; color: #C9D1E0; }
.srcs .s p.t { font-family: 'Space Grotesk', Arial, sans-serif; font-weight: 600; color: #F7F6F2; }
.srcs .s p.t span { color: #F2994A; }
.dm .tools { margin-top: 20px; }
.hyp { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; margin-top: 32px; }
.hcol { background: #F7F6F2; border-top: 6px solid #B4530F; padding: 20px 28px 24px; animation: rise 0.6s ease-out both; }
.hcol:nth-child(2) { animation-delay: 0.12s; }
.hcol:nth-child(3) { animation-delay: 0.24s; }
.hcol .h { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 700; line-height: 1.1; margin: 0 0 12px; color: #14213D; }
.hcol .h span { color: #B4530F; }
.hcol p.m { font-size: 24px; line-height: 1.3; margin: 0 0 14px; color: #3D4A63; }
.hcol p.m b { color: #14213D; }

.meta { font-size: 24px; line-height: 1.3; margin: 16px 0 0; color: #5B6478; }
.hl2 { display: grid; grid-template-columns: 1fr 1fr; gap: 32px; margin-top: 32px; }
.hl2 .col { background: #F7F6F2; border-top: 6px solid #14213D; padding: 20px 28px 16px; }
.hl2 .col.lim { border-top-color: #B4530F; }
.hl2 .col h3 { margin: 0 0 12px; }
.hl2 .col p { font-size: 24px; line-height: 1.3; margin: 0 0 12px; color: #3D4A63; }
.hl2 .col p b { color: #14213D; }
.fuentes .srcs { gap: 32px; margin-top: 64px; }
.fuentes .srcs .s { padding: 40px 40px; border-top: 6px solid #F2994A; }
.fuentes .srcs .s p { font-size: 30px; line-height: 1.35; }
.fuentes .srcs .s p.t { font-size: 44px; margin-bottom: 8px; }
.fuentes .srcs .s p.org { font-size: 24px; color: #F2994A; margin-bottom: 20px; }
.fuentes .meta { font-size: 30px; margin-top: 56px; }
/* Diapositiva 5: el periodo de cada fuente, abajo y alineado en las tres tarjetas */
.fuentes .srcs .s { display: flex; flex-direction: column; }
.fuentes .srcs .s p.per { margin-top: auto; padding-top: 18px; border-top: 1px solid #3D4A63; font-size: 26px; font-weight: 600; color: #F7F6F2; }
.fuentes .srcs .s p.per::before { content: ""; display: block; height: 0; }
.fuentes .srcs .s p:nth-last-child(2) { margin-bottom: 28px; }
.res-mod { margin: 40px 0 0; padding-left: 34px; font-size: 30px; line-height: 1.45; color: #2A3550; }
.res-mod li { margin-bottom: 14px; }
.res-mod li::marker { color: #F2994A; }
.res-mod code, .vars code { font-family: 'Courier New', monospace; font-weight: 700; color: #14213D; }
.dl .tabla-t { margin-top: 34px; margin-bottom: 14px; }
.dl table.muestra td { padding: 11px 12px; }
.dl table.muestra th { padding: 11px 12px; }
.dl .dl2 { margin-top: 48px; gap: 40px; }
.dl .norm2 { padding: 22px 28px; }
.dl .norm2 .nt { margin-bottom: 16px; }
.dl .norm2 table.ab td { padding: 14px 12px; }
.dl .vars p { padding: 9px 0; font-size: 21px; }
.dl2 { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 24px; }
.vars p { margin: 0; padding: 5px 0; font-size: 20px; color: #3D4A63; border-top: 1px solid #EEECE6; }
.vars p span { color: #9AA5B8; font-size: 17px; }
.tabla-t { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 28px; font-weight: 600; margin: 28px 0 10px; color: #14213D; }
.tabla-t span { font-family: 'Inter', Arial, sans-serif; font-size: 22px; font-weight: 400; color: #5B6478; }
table.muestra { border-collapse: collapse; width: 100%; font-size: 21px; font-family: 'Inter', Arial, sans-serif; }
table.muestra th { background: #14213D; color: #F7F6F2; text-align: left; padding: 9px 12px; font-weight: 600; font-family: 'Courier New', monospace; }
table.muestra td { padding: 8px 12px; border-bottom: 1px solid #D8D3C7; color: #14213D; white-space: nowrap; font-family: 'Courier New', monospace; }
table.muestra tr:nth-child(even) td { background: #EFECE4; }
table.muestra td.marca { color: #B4530F; font-weight: 700; }
table.eda { border-collapse: collapse; width: 100%; margin-top: 40px; font-size: 25px; }
table.eda th { background: #14213D; color: #F7F6F2; text-align: left; padding: 14px 18px; font-family: 'Space Grotesk', Arial, sans-serif; font-weight: 600; font-size: 26px; }
table.eda td { padding: 13px 18px; border-bottom: 1px solid #D8D3C7; color: #14213D; vertical-align: top; line-height: 1.3; }
table.eda td:first-child { font-weight: 600; }
table.eda td:last-child { color: #B4530F; font-weight: 600; }
.estrella { display: flex; align-items: stretch; gap: 0; margin-top: 36px; }
.estrella .tb { background: #FFFFFF; border: 2px solid #14213D; border-radius: 10px; padding: 18px 24px; flex: 1; }
.estrella .tb.hecho { background: #14213D; color: #F7F6F2; flex: 1.35; }
.estrella .tb p { margin: 0; font-size: 23px; line-height: 1.35; font-family: 'Courier New', monospace; }
.estrella .tb p.n { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 700; margin-bottom: 2px; }
.estrella .tb p.f { font-family: 'Inter', Arial, sans-serif; font-size: 22px; color: #B4530F; font-weight: 600; margin-bottom: 8px; }
.estrella .tb.hecho p.f { color: #F2994A; }
.estrella .une { align-self: center; width: 40px; border-top: 4px solid #14213D; }
.integridad { font-size: 23px; font-weight: 600; text-align: center; margin: 18px 0 0; color: #14213D; }
.integridad span { color: #B4530F; }
.insights { display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; margin-top: 48px; }
.ins { background: #1F2E50; border-top: 6px solid #F2994A; border-radius: 8px; padding: 26px 30px; animation: rise 0.6s ease-out both; }
.ins:nth-child(2) { animation-delay: 0.1s; } .ins:nth-child(3) { animation-delay: 0.2s; }
.ins:nth-child(4) { animation-delay: 0.3s; } .ins:nth-child(5) { animation-delay: 0.4s; } .ins:nth-child(6) { animation-delay: 0.5s; }
.ins .tag { display: inline-block; font-size: 20px; padding: 4px 14px; background: #F2994A; color: #14213D; font-weight: 700; }
.ins .num { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 60px; font-weight: 700; line-height: 1.05; margin: 0 0 6px; color: #F7F6F2; }
.ins .tit { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 30px; font-weight: 600; margin: 0 0 8px; color: #F2994A; }
.ins .txt { font-size: 23px; line-height: 1.35; margin: 0; color: #C9D1E0; }
.hall2 .h2t { display: grid; grid-template-columns: 1.5fr 50px 1.3fr 50px 0.6fr; gap: 18px 0; margin-top: 44px; align-items: stretch; }
.hall2 .h2h { font-size: 22px; letter-spacing: 0.12em; text-transform: uppercase; color: #9AA5B8; font-weight: 600; padding: 0 28px; }
.hall2 .h2v, .hall2 .h2d, .hall2 .h2p { background: #1F2B4A; border-radius: 10px; padding: 20px 28px; font-size: 26px; line-height: 1.3; color: #E8E6DF; display: flex; flex-direction: column; justify-content: center; }
.hall2 .h2v { border-top: 4px solid #F2994A; }
.hall2 .h2n { font-size: 40px; font-weight: 800; color: #FFFFFF; margin-bottom: 4px; }
.hall2 .h2d { color: #FFFFFF; font-weight: 600; }
.hall2 .h2p { color: #F2994A; font-weight: 700; font-size: 30px; text-align: center; align-items: center; }
.hall2 .h2a { display: flex; align-items: center; justify-content: center; font-size: 36px; color: #F2994A; }
.hall .insights { grid-template-columns: repeat(2, 1fr); gap: 26px 32px; margin-top: 40px; }
.hall .ins .txt { font-size: 26px; }
.hall .ins { padding: 36px 40px; }
.hall .ins .num { font-size: 72px; margin-bottom: 10px; }
.hall .ins .tit { font-size: 34px; margin-bottom: 12px; }
.hall .insights { gap: 34px 36px; margin-top: 48px; }
.preg { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 60px; font-weight: 700; line-height: 1.1; margin: 0; }
.preg span { color: #F2994A; }
.p1 { display: grid; grid-template-columns: 1.1fr 1fr; gap: 48px; margin-top: 44px; }
.p1 h3 { font-size: 30px; margin: 0 0 16px; color: #B4530F; }
.formula { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 46px; font-weight: 700; color: #14213D; background: #E9E6DD; border-radius: 8px; padding: 22px 28px; margin: 0 0 18px; }
.formula small { display: block; font-family: 'Inter', Arial, sans-serif; font-size: 22px; font-weight: 400; color: #3D4A63; margin-top: 8px; }
.p1 p.e { font-size: 25px; line-height: 1.4; margin: 0 0 12px; color: #2A3550; }
.escala { display: flex; flex-direction: column; gap: 10px; }
.escala div { display: flex; justify-content: space-between; align-items: center; border-radius: 8px; padding: 14px 22px; font-size: 26px; font-weight: 600; }
.escala div span { font-family: 'Space Grotesk', Arial, sans-serif; font-weight: 700; }
.escala .n1 { background: #E9E6DD; color: #14213D; } .escala .n2 { background: #F6C79D; color: #14213D; }
.escala .n3 { background: #F2994A; color: #14213D; } .escala .n4 { background: #B4530F; color: #F7F6F2; }
.escala p { font-size: 20px; color: #5B6478; margin: 4px 0 0; }
.demostrar { margin-top: 36px; background: #14213D; color: #F7F6F2; border-radius: 8px; padding: 24px 32px; font-size: 30px; line-height: 1.35; }
.demostrar b { color: #F2994A; }
section.compacta { padding: 88px 112px; }
.compacta .preg { font-size: 54px; }
.preg.p2q span { color: #F2994A; }
.p2q { color: #14213D; }
.p2q span { margin-right: 4px; }
.metodo2 { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 600; color: #B4530F; margin: 10px 0 0; }
.compacta .p1 { margin-top: 28px; gap: 40px; }
.compacta .p1 h3 { font-size: 27px; margin-bottom: 12px; }
.compacta .formula { font-size: 40px; padding: 16px 24px; margin-bottom: 12px; }
.compacta .p1 p.e { font-size: 23px; margin-bottom: 8px; }
.compacta .escala { gap: 8px; }
.compacta .escala div { padding: 10px 20px; font-size: 23px; }
.complementos { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin-top: 26px; }
.complementos div { background: #E9E6DD; border-top: 5px solid #14213D; border-radius: 8px; padding: 16px 20px; }
.complementos p { margin: 0; font-size: 21px; line-height: 1.35; color: #2A3550; }
.complementos p.c { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 25px; font-weight: 700; color: #14213D; margin-bottom: 6px; }
.compacta .demostrar { margin-top: 24px; padding: 18px 28px; font-size: 27px; }
table.metodo { border-collapse: collapse; width: 100%; margin-top: 30px; font-size: 23px; }
table.metodo th { background: #14213D; color: #F7F6F2; text-align: left; padding: 12px 18px; font-family: 'Space Grotesk', Arial, sans-serif; font-size: 25px; font-weight: 600; }
table.metodo td { padding: 12px 18px; border-bottom: 1px solid #D8D3C7; color: #2A3550; vertical-align: top; line-height: 1.3; }
table.metodo td:first-child { font-family: 'Space Grotesk', Arial, sans-serif; font-weight: 700; color: #14213D; width: 19%; }
table.metodo td:nth-child(2) { width: 41%; }
table.metodo td:last-child { color: #14213D; }
table.metodo td:last-child b { color: #B4530F; }
.respuesta { margin-top: 24px; background: #14213D; color: #F7F6F2; border-radius: 8px; padding: 18px 28px; font-size: 26px; line-height: 1.35; }
.respuesta b { color: #F2994A; }
.met-cab, .met-fila { display: grid; grid-template-columns: 1.15fr 1fr 1.15fr; gap: 48px; }
.met-cab { background: #14213D; color: #F7F6F2; border-radius: 8px; padding: 16px 28px; margin-top: 32px; font-family: 'Space Grotesk', Arial, sans-serif; font-size: 30px; font-weight: 600; }
.met-filas { flex: 1; display: grid; grid-template-rows: 1fr 1fr; }
.met-fila { padding: 26px 28px; align-items: center; }
.met-fila + .met-fila { border-top: 3px dashed #C9C3B5; }
.met-fila .nom { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 46px; font-weight: 700; color: #14213D; margin: 0 0 10px; line-height: 1.1; }
.met-fila .res { font-size: 28px; color: #3D4A63; margin: 0; }
.met-fila .res b { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 58px; color: #B4530F; }
.met-fila .int { font-size: 26px; line-height: 1.4; color: #14213D; margin: 12px 0 0; }
.met-fila .txt { font-size: 29px; line-height: 1.45; color: #2A3550; margin: 0; }
.met-fila .form { font-family: 'Inter', Arial, sans-serif; font-size: 36px; font-weight: 700; color: #14213D; background: #E9E6DD; border-radius: 8px; padding: 16px 22px; margin: 0 0 10px; text-align: center; letter-spacing: 0.02em; }
.met-fila .form i { font-style: italic; font-weight: 600; }
.met-fila .form sub, .met-fila .form sup { font-size: 0.6em; font-weight: 600; }
.met-fila .nota { font-size: 23px; color: #5B6478; margin: 0 0 16px; }
.barra { display: grid; grid-template-columns: repeat(4, 1fr); border-radius: 6px; overflow: hidden; }
.barra div { padding: 10px 6px; font-size: 22px; font-weight: 700; text-align: center; line-height: 1.2; }
.barra div span { display: block; font-weight: 400; font-size: 19px; }
.marcas { display: grid; grid-template-columns: repeat(4, 1fr); margin-top: 8px; }
.marcas p { margin: 0; font-size: 20px; font-weight: 700; color: #B4530F; text-align: center; white-space: nowrap; }
.p2 .met-cab { margin-top: 20px; }
.p2 .evalua { margin: 14px 0 0; background: #E9E6DD; border-radius: 8px; padding: 12px 24px; font-size: 22px; line-height: 1.4; color: #2A3550; }
.p2 .evalua b { color: #14213D; }
.p2 .met-filas { grid-template-rows: repeat(4, 1fr); }
.p2 .met-fila { padding: 12px 28px; }
.p2 .met-fila .nom { font-size: 32px; margin-bottom: 4px; }
.p2 .met-fila .fun { font-size: 21px; }
.p2 .met-fila .txt { font-size: 22px; line-height: 1.4; }
.p2 .met-fila .res2 { font-size: 40px; margin-bottom: 2px; }
/* Diapositiva 10 (HHI y CR3): las tres columnas empiezan a la misma altura y las filas se reparten */
.p1c .met-filas { grid-template-rows: auto auto; align-content: space-evenly; }
.p1c .met-fila { align-items: start; padding: 34px 28px; }
.p1c .met-fila .nom { margin: 0 0 18px; }
.p1c .met-fila .form { margin-top: 0; }
.p1c .met-fila .int { font-size: 28px; }
/* Fila del HHI: la fórmula y el resultado empiezan a la altura de la escala (debajo de «Índice HHI») */
.p1c .met-fila > div:nth-child(2), .p1c .met-fila > div:nth-child(3) { padding-top: 82px; }   /* HHI y CR3: debajo del nombre */
.p2 .met-fila .int { font-size: 21px; margin: 0; }
.p2 .met-fila.elegida { background: #FCEBDD; border-radius: 8px; }
.p2m .met-cab { margin-top: 18px; }
.p2m .met-fila { padding: 20px 28px; }
.p2m .met-fila .nom { font-size: 40px; }
.p2m .met-fila .fun { font-size: 23px; }
.p2m .form { font-size: 30px !important; padding: 12px 18px !important; }
.codigo { font-family: 'Courier New', monospace; font-size: 18px; line-height: 1.45; background: #14213D; color: #F7F6F2; border-radius: 8px; padding: 12px 16px; margin: 0; white-space: pre; overflow: hidden; }
.codigo .c { color: #9AA5B8; }
.codigo .k { color: #F2994A; }

/* Modelo de datos: estandarización de formatos */
.norm2 { background: #FFFFFF; border-radius: 10px; padding: 16px 24px; border-top: 5px solid #14213D; margin-top: 26px; }
.norm2 .nt { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 26px; font-weight: 700; color: #14213D; margin: 0 0 10px; }
.norm2 .nt span { font-family: 'Inter', Arial, sans-serif; font-size: 20px; font-weight: 400; color: #5B6478; }
.norm2 table.ab { width: 100%; border-collapse: collapse; font-family: 'Courier New', monospace; font-size: 22px; }
.norm2 table.ab th { text-align: left; font-family: 'Inter', Arial, sans-serif; font-size: 19px; font-weight: 600; color: #5B6478; padding: 4px 12px; }
.norm2 table.ab td { padding: 8px 12px; color: #5B6478; border-top: 1px solid #EEECE6; }
.norm2 table.ab tr.ok td { color: #14213D; font-weight: 700; background: #FBE3CC; }
.norm2 table.ab td.et { font-family: 'Inter', Arial, sans-serif; font-weight: 700; color: #B4530F; width: 150px; }
.norm2 table.ab tr.ok td.et { color: #14213D; }
.norm2 .nr { display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; }
.norm2 .nr div { background: #F1EFE9; border-radius: 8px; padding: 10px 14px; font-size: 21px; display: flex; flex-direction: column; align-items: center; gap: 2px; }
.norm2 .a { color: #5B6478; font-family: 'Courier New', monospace; }
.norm2 .fl { color: #B4530F; font-weight: 700; }
.norm2 .d { color: #14213D; font-weight: 700; font-family: 'Courier New', monospace; }
.norm { display: grid; grid-template-columns: 1.15fr 1fr; gap: 28px; margin-top: 26px; }
.norm .nb { background: #FFFFFF; border-radius: 10px; padding: 14px 22px; border-top: 5px solid #14213D; }
.norm .nt { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 24px; font-weight: 700; color: #14213D; margin: 0 0 8px; }
.norm .nf { display: grid; grid-template-columns: 1fr auto 1fr; gap: 12px; align-items: baseline; font-size: 19px; color: #3D4A63; padding: 4px 0; border-top: 1px solid #EEECE6; }
.norm .nb:last-child .nf { grid-template-columns: 120px 1fr; }
.norm .nf .fl { color: #B4530F; font-weight: 700; }
.norm .nf .d { color: #14213D; }
.norm code { font-family: 'Courier New', monospace; font-weight: 700; color: #14213D; }

/* Diapositiva 7: la historia de la separación (gráfico del notebook + 3 pasos) */
section.sep2 { padding: 64px 60px 56px 32px; }
.sep2 h2 { font-size: 60px; }
.sep2-sub { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 34px; font-weight: 600; color: #B4530F; margin: 10px 0 0; }
.sep2-cuerpo { display: grid; grid-template-columns: 2.5fr 1fr; gap: 56px; margin-top: 20px; flex: 1; min-height: 0; }
.sep2-graf { background: #FFFFFF; border-radius: 12px; padding: 8px 6px; display: flex; flex-direction: column; min-height: 0; }
.sep2-tag { font-size: 22px; color: #5B6478; margin: 0 0 8px; }
.sep2-tag .fuente { display: inline-block; background: #14213D; color: #F7F6F2; font-weight: 700; border-radius: 6px; padding: 3px 12px; margin-right: 10px; }
.p1g-cuerpo { display: grid; grid-template-columns: 1.55fr 1fr; gap: 36px; margin-top: 26px; flex: 1; min-height: 0; }
.p1g-graf { background: #FFFFFF; border-radius: 12px; padding: 14px 16px; display: flex; flex-direction: column; min-height: 0; }
.p1g-tag { display: flex; flex-direction: column; gap: 6px; font-size: 26px; color: #14213D; margin: 0 0 6px; }
.p1g-tag > span { font-size: 20px; color: #5B6478; }
.p1g-tag .fuente { background: #14213D; color: #F7F6F2; font-weight: 700; border-radius: 6px; padding: 3px 12px; margin-right: 10px; }
.p1g-img { width: 100%; flex: 1; min-height: 0; object-fit: contain; }
.p1g-escala { margin-top: 10px; font-size: 19px; color: #3D4A63; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; border-top: 1px solid #EEECE6; padding-top: 10px; }
.p1g-escala span { border-radius: 6px; padding: 3px 10px; color: #14213D; font-weight: 600; }
.hhi2 { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 8px; }
.hhi2 .et { font-size: 22px; font-weight: 700; margin: 0; }
.hhi2 .v { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 48px; font-weight: 700; margin: 0; line-height: 1.1; }
.hhi2 .n { font-size: 22px; color: #3D4A63; margin: 0; }
.cr3t { border-collapse: collapse; width: 100%; font-size: 21px; margin: 8px 0 2px; }
.cr3t td { padding: 3px 10px; color: #5B6478; border-bottom: 1px solid #EEECE6; }
.cr3t td:first-child { width: 30px; text-align: center; }
.cr3t td:nth-child(3), .cr3t td:nth-child(5) { text-align: right; }
.cr3t td:nth-child(4) { padding-left: 24px; }
.cr3t tr.cab td { font-weight: 700; font-size: 19px; border-bottom: 2px solid #E9E6DD; }
.cr3t tr.top td { background: #FBE3CC; color: #14213D; font-weight: 700; }
.cr3s { font-family: 'Inter', Arial, sans-serif; font-size: 20px; font-weight: 400; color: #5B6478; margin-left: 8px; }
.p1g-der { display: flex; flex-direction: column; gap: 20px; }
.p1g-caja { background: #FFFFFF; border-radius: 12px; padding: 18px 24px; border-left: 8px solid #14213D; }
.p1g-caja .nm { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 700; color: #14213D; margin: 0 0 6px; }
.p1g-caja .form { display: inline-block; background: #E9E6DD; border-radius: 8px; padding: 6px 16px; font-size: 26px; font-weight: 700; color: #14213D; margin: 8px 0 4px; }
.p1g-caja .nota { font-size: 18px; color: #5B6478; margin: 0; }
.p1g-caja .res2 { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 52px; font-weight: 700; color: #B4530F; margin: 6px 0 0; line-height: 1.1; }
.p1g-caja .int { font-size: 22px; line-height: 1.4; color: #3D4A63; margin: 4px 0 0; }
.p1g-caja .int b { color: #14213D; }
.sep2-img { width: 100%; flex: 1; min-height: 0; object-fit: contain; }
.sep2-falta { font-size: 26px; color: #B4530F; margin: auto; text-align: center; }
.sep2-pasos { display: flex; flex-direction: column; gap: 14px; }
.sep2-paso { display: flex; gap: 20px; align-items: flex-start; background: #FFFFFF; border-radius: 12px; padding: 18px 22px; border-left: 8px solid #14213D; }
.sep2-paso.fv { background: #FCEBDD; border-left-color: #F2994A; }
.sep2-paso .n { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 52px; font-weight: 700; line-height: 1; color: #14213D; margin: 0; width: 40px; }
.sep2-paso.fv .n { color: #B4530F; }
.sep2-paso .t { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 32px; font-weight: 700; color: #14213D; margin: 0 0 4px; }
.sep2-paso .d { font-size: 26px; line-height: 1.35; color: #3D4A63; margin: 0; }
.sep2-paso.fv .d b { color: #B4530F; }
.sep2-code { font-size: 20px; line-height: 1.45; padding: 14px 18px; }

/* Diapositiva 8: cómo se separan chips y fotovoltaica por código */
.sep-arbol { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 28px; margin-top: 30px; }
.sep-col { background: #FFFFFF; border-radius: 12px; padding: 22px 28px; border-top: 8px solid #14213D; display: flex; flex-direction: column; }
.sep-col.fv { background: #FCEBDD; border-top-color: #F2994A; }
.sep-part { font-size: 20px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #5B6478; margin: 0; }
.sep-nom { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 30px; font-weight: 700; color: #14213D; margin: 4px 0 12px; line-height: 1.15; }
.sep-cod { font-size: 22px; color: #3D4A63; margin: 0 0 5px; }
.sep-cod b { font-family: 'Courier New', monospace; color: #14213D; }
.sep-2022 { margin-top: 10px; font-weight: 700; color: #B4530F; }
.sep-blo { margin: auto 0 0; padding-top: 10px; border-top: 2px solid #E2DED4; font-size: 26px; font-weight: 700; color: #14213D; }
.sep-col.fv .sep-blo { color: #B4530F; border-top-color: #F6C79D; }
.sep-pie { display: grid; grid-template-columns: 1fr 1.05fr; gap: 28px; margin-top: 26px; align-items: stretch; }
.sep-code { font-size: 21px; padding: 18px 22px; line-height: 1.5; }
.sep-res { background: #FFFFFF; border-radius: 8px; padding: 14px 20px; border: 2px solid #E2DED4; }
.sep-res .q { font-size: 18px; color: #5B6478; margin: 0 0 8px; }
.sep-img { width: 100%; display: block; }
.sep-res .n { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 26px; font-weight: 700; color: #F7F6F2; margin: 0; }
.sep-res .n.fvn { color: #F2994A; }
.sep-res .t { font-size: 21px; color: #14213D; margin: 10px 0 0; line-height: 1.35; }
.sep-res .t b { color: #B4530F; }
.p2m .res2 { font-size: 46px !important; }
.p2m .int { font-size: 22px !important; }
.p2m .mini { font-size: 20px; color: #5B6478; margin: 4px 0 8px; }
.p2m .met-fila .nom { font-size: 36px; margin-bottom: 6px; }
.qqp { margin: 0; font-size: 19px; line-height: 1.35; color: #3D4A63; }
.qqp + .qqp { margin-top: 4px; }
.qqp b { color: #B4530F; }
.p2m .codigo { font-size: 16px; padding: 10px 14px; }
.mase { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 34px; flex: 1; }
.mase .bloque { background: #FFFFFF; border-top: 6px solid #14213D; border-radius: 8px; padding: 18px 26px; }
.mase .bloque + .bloque { border-top-color: #F2994A; }
.mase h3 { font-size: 30px; margin: 0 0 12px; color: #14213D; }
.mase p { font-size: 24px; line-height: 1.45; color: #2A3550; margin: 0 0 12px; }
.mase .form { font-family: 'Inter', Arial, sans-serif; font-size: 30px; font-weight: 700; color: #14213D; background: #E9E6DD; border-radius: 8px; padding: 14px 18px; text-align: center; }
.mase .lee { display: grid; grid-template-columns: auto 1fr; gap: 8px 16px; font-size: 24px; margin: 0 0 14px; }
.mase .lee span { font-family: 'Space Grotesk', Arial, sans-serif; font-weight: 700; color: #B4530F; }
.mase .codigo { font-size: 18px; }
.p2v .tit { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 64px; font-weight: 700; color: #14213D; margin: 0; line-height: 1.1; }
.p2v .eyebrow { margin-bottom: 14px; }
.cards2 { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 90px; }
.card { background: #FFFFFF; border-radius: 22px; padding: 44px 48px; box-shadow: 0 2px 10px rgba(20,33,61,0.06); }
.card.osc { background: #14213D; }
.card .ico { width: 64px; height: 64px; border-radius: 14px; background: #E9EDF2; display: flex; align-items: center; justify-content: center; margin-bottom: 30px; }
.card.osc .ico { background: #2A3A5C; }
.card .et { font-size: 20px; font-weight: 700; letter-spacing: 0.04em; color: #5B6478; margin: 0 0 10px; text-transform: uppercase; }
.card.osc .et { color: #F2994A; }
.card .gr { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 50px; font-weight: 700; color: #14213D; margin: 0 0 16px; line-height: 1.1; }
.card.osc .gr { font-family: 'Courier New', monospace; font-size: 42px; color: #F7F6F2; }
.card .tx { font-size: 27px; line-height: 1.5; color: #3D4A63; margin: 0; }
.card.osc .tx { color: #D7DCE6; }
.card.osc .tx b { color: #F7F6F2; }
.pie3 { margin-top: auto; border-top: 2px solid #E2DED4; padding-top: 22px; font-size: 26px; color: #3D4A63; }
.pie3 b { color: #14213D; }
.cards3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; margin-top: 70px; align-items: start; }
.cards3 .card { padding: 34px 36px; }
.cards3 .cab { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 18px; }
.cards3 .cab p { margin: 0; }
.cards3 .nm { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 36px; font-weight: 700; color: #14213D; }
.cards3 .ms { font-family: 'Courier New', monospace; font-size: 32px; font-weight: 700; color: #5B6478; }
.cards3 .fm { font-family: 'Courier New', monospace; font-size: 22px; font-weight: 700; color: #14213D; background: #EEF1F5; border-radius: 10px; padding: 14px 16px; text-align: center; margin: 0 0 22px; }
.cards3 .tx { font-size: 24px; line-height: 1.5; color: #2A3550; margin: 0 0 6px; }
.barras { background: #FFFFFF; border-radius: 22px; padding: 40px 48px; margin-top: 70px; box-shadow: 0 2px 10px rgba(20,33,61,0.06); }
.barras .top { display: flex; justify-content: space-between; margin-bottom: 26px; }
.barras .top p { margin: 0; font-size: 22px; font-weight: 600; color: #5B6478; }
.barras .top p.f { font-family: 'Courier New', monospace; font-weight: 700; color: #B4530F; }
.barra-f { display: grid; grid-template-columns: 300px 1fr 110px; align-items: center; gap: 24px; margin: 18px 0; }
.barra-f .n { font-size: 28px; color: #14213D; margin: 0; }
.barra-f .fondo { background: #EEF1F5; border-radius: 6px; height: 40px; }
.barra-f .fondo div { height: 40px; border-radius: 6px; }
.barra-f .v { font-family: 'Courier New', monospace; font-size: 30px; font-weight: 700; color: #3D4A63; margin: 0; text-align: right; }
.barra-f.el .n, .barra-f.el .v { color: #B4530F; font-weight: 700; }
.barra-f.el .fondo { background: #FCEBDD; }
.final { display: grid; grid-template-columns: 1fr auto; gap: 30px; margin-top: auto; align-items: stretch; }
.final .msj { background: #14213D; color: #F7F6F2; border-radius: 14px; padding: 26px 32px; font-size: 27px; display: flex; align-items: center; }
.final .msj b { color: #F7F6F2; }
.final .tot { background: #FCEBDD; border-radius: 14px; padding: 20px 32px; text-align: right; }
.final .tot p { margin: 0; }
.final .tot .l { font-size: 20px; font-weight: 700; color: #B4530F; letter-spacing: 0.04em; }
.final .tot .n { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 46px; font-weight: 700; color: #14213D; }
.flujo { display: grid; grid-template-columns: 1fr auto 1fr auto 1fr; gap: 18px; align-items: stretch; margin-top: 44px; }
.flujo .pa { background: #FFFFFF; border-radius: 16px; padding: 24px 28px; border-top: 6px solid #F2994A; }
.flujo .pa p { margin: 0; }
.flujo .pa .n { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 22px; font-weight: 700; color: #B4530F; }
.flujo .pa .t { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 34px; font-weight: 700; color: #14213D; margin: 4px 0 8px; }
.flujo .pa .d { font-size: 23px; line-height: 1.4; color: #3D4A63; }
.flujo .fl { align-self: center; font-size: 46px; color: #B4530F; }
.mx { display: grid; grid-template-columns: 1.25fr 1fr; gap: 44px; margin-top: 28px; }
.mx-grid { display: grid; grid-template-columns: 70px repeat(3, 1fr); grid-template-rows: 54px repeat(3, 1fr); gap: 10px; }
.mx-grid .h { display: flex; align-items: center; justify-content: center; font-family: 'Space Grotesk', Arial, sans-serif; font-size: 24px; font-weight: 700; color: #14213D; text-align: center; line-height: 1.1; }
.mx-grid .h span { display: block; font-family: 'Inter', Arial, sans-serif; font-size: 16px; font-weight: 400; color: #5B6478; }
.mx-grid .cel { border-radius: 12px; padding: 12px 14px; background: #EEECE6; color: #5B6478; border: 3px solid transparent; }
.mx-grid .cel.si { background: #FCEBDD; border-color: #F2994A; color: #14213D; }
.mx-grid .cel p { margin: 0; }
.mx-grid .cel .k { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 22px; font-weight: 700; }
.mx-grid .cel .nn { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 40px; font-weight: 700; line-height: 1; margin: 4px 0; }
.mx-grid .cel .e { font-size: 17px; line-height: 1.3; }
.mx-exp p { font-size: 23px; line-height: 1.45; color: #2A3550; margin: 0 0 14px; }
.decision { background: #14213D; color: #F7F6F2; border-radius: 14px; padding: 20px 26px; font-size: 25px; line-height: 1.45; }
.decision b { color: #F2994A; }
.crit { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
.crit div { background: #FFFFFF; border-radius: 12px; padding: 16px 20px; border-left: 6px solid #14213D; }
.crit p { margin: 0; font-size: 21px; line-height: 1.35; color: #3D4A63; }
.crit p.c { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 27px; font-weight: 700; color: #14213D; margin-bottom: 4px; }
.rank { background: #FFFFFF; border-radius: 16px; padding: 22px 26px; }
.rank .fila { display: grid; grid-template-columns: 34px 220px 1fr 80px; align-items: center; gap: 12px; margin: 9px 0; font-size: 21px; color: #14213D; }
.rank .fila .bar { height: 22px; border-radius: 5px; }
.rank .fila .v { font-family: 'Courier New', monospace; font-weight: 700; text-align: right; }
.rank24 .fila { grid-template-columns: 26px 150px 1fr 62px; gap: 8px; margin: 5px 0; font-size: 17px; }
.rank24 .fila .bar { height: 16px; }
.mx.llena { flex: 1; align-items: stretch; margin-bottom: 28px; }
.mx.llena > div:not(.mx-grid) { display: flex; flex-direction: column; min-height: 0; }
.mx.llena > .mx-grid { display: grid; }
.mx.llena .crit { flex: 1; grid-auto-rows: 1fr; }
.mx.llena .crit div { display: flex; flex-direction: column; justify-content: center; }
.mx.llena .crit p { font-size: 24px; }
.mx.llena .crit p.c { font-size: 31px; }
.mx.llena .rank { flex: 1; display: flex; flex-direction: column; }
.mx.llena .rank .cols { flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 0 26px; }
.mx.llena .rank .cols > div { display: flex; flex-direction: column; justify-content: space-between; }
.mx.llena .rank24 .fila { font-size: 20px; margin: 0; grid-template-columns: 28px 170px 1fr 68px; }
.mx.llena .rank24 .fila .bar { height: 20px; }
.mx.llena .mx-grid { flex: 1; }
.mx.llena .mx-exp p { font-size: 25px; }
table.esc { border-collapse: collapse; width: 100%; font-size: 24px; margin-top: 30px; background: #FFFFFF; border-radius: 12px; overflow: hidden; }
table.esc th { background: #14213D; color: #F7F6F2; padding: 12px 16px; text-align: right; font-family: 'Space Grotesk', Arial, sans-serif; font-weight: 600; }
table.esc th:first-child, table.esc td:first-child { text-align: left; }
table.esc td { padding: 12px 16px; text-align: right; border-bottom: 1px solid #E2DED4; color: #2A3550; }
table.esc tr.el td { background: #FCEBDD; color: #14213D; font-weight: 700; }
.met-fila .fun { font-size: 25px; line-height: 1.4; color: #3D4A63; margin: 0; }
.met-fila .res2 { font-family: 'Space Grotesk', Arial, sans-serif; font-size: 58px; font-weight: 700; color: #B4530F; margin: 0 0 6px; line-height: 1; }
"""

# ---------------------------------------------------------------------------
# Diapositivas 1 a 6 (copiadas de Slides el 22 nov 2026)
# ---------------------------------------------------------------------------
img_portada = imagen("portada")
html_img_portada = (
    f'<img src="{img_portada}" alt="Cadena de suministro y análisis de datos" '
    'style="position:absolute; bottom:168px; left:calc(50% - 39px); width:1118px; height:414px; '
    'object-fit:cover; transform:translateX(-50%)">'
    if img_portada else ""
)

PORTADA = f"""
<section style="background:#14213d">
  <p style="position:absolute; top:157px; left:50%; width:1578px; font-family:'Space Grotesk', Arial, sans-serif; font-size:60px; font-weight:700; line-height:1; color:#f7f6f2; transform:translateX(-50%)">¿Existe riesgo de dependencia de proveedores en las importaciones de chips de España?</p>
  {html_img_portada}
  <h1 style="position:absolute; bottom:24px; left:33px; width:1300px; font-size:35px; font-weight:700; color:#f7f6f2">IT ACADEMY &nbsp;· &nbsp;DATA ANALYTICS &nbsp;· &nbsp;PROYECTO FINAL</h1>
  <h1 style="position:absolute; bottom:24px; right:48px; font-size:40px; font-weight:700; color:#f7f6f2; text-align:right">Jessica Beltran Rodriguez</h1>
</section>
"""

CRISIS = """
<section class="dark impacto with-footer crisis2">
<p class="eyebrow">La crisis de los chips · 2020–2022</p>
<h2>Fallaron los chips y <b>se paró todo</b></h2>
<p class="lead" style="color:#C9D1E0">Con la pandemia se disparó la demanda de ordenadores, móviles y consolas. Las fábricas, concentradas en pocos países de Asia, ya iban al límite.</p>
<div class="clips">
<div class="clip"><p class="src">El Independiente · 30 may 2021</p><p class="hl"><a href="https://www.elindependiente.com/espana/2021/05/30/lavadoras-smartphones-y-camiones-la-crisis-de-los-microchips-provoca-un-efecto-domino-mundial-en-todos-los-sectores/">«La crisis de los microchips provoca un efecto dominó mundial en todos los sectores»</a></p></div>
<div class="clip"><p class="src">Vandal · 23 mar 2021</p><p class="hl"><a href="https://vandal.elespanol.com/noticia/1350742789/la-escasez-de-chips-que-afecta-a-ps5-xbox-y-graficas-se-ha-convertido-en-una-crisis/">«La escasez de chips que afecta a PS5, Xbox y gráficas…»</a></p></div>
<div class="clip now"><p class="src">Y ahora · Híbridos y Eléctricos · 11 nov 2026</p><p class="hl"><a href="https://www.hibridosyelectricos.com/coches/una-nueva-crisis-chips-ia-ya-pone-contra-cuerdas-coches-este-ceo-alerta-graves-problemas_90473_102.html">«¿Una nueva crisis de los chips?»</a></p></div>
</div>
<div class="stats">
<div class="stat"><p class="num">+200,000 M$</p><p class="txt">perdidos por la automoción mundial en 2021 por la falta de chips (estimación)</p></div>
<div class="stat"><p class="num">+40,000</p><p class="txt">trabajadores en ERTE en las fábricas de coches de España por la falta de chips (sep 2021)</p></div>
<div class="stat asia"><p class="num">42 %</p><p class="txt">del valor de los chips que importa España viene de Asia (2022–2025); antes de la crisis, el 30 %</p></div>
</div>
<p class="source">Fuentes: El Independiente (2021); Vandal (2021); Híbridos y Eléctricos (2026); ONU-DESA (2023); Infobae (2021); Datacomex.</p>
</section>
"""


JIT = """
<section class="light with-footer jit">
<p class="eyebrow">Por qué importa conocer a los proveedores</p>
<h2>Just in time: poco stock, cero margen</h2>
<div class="jit-g">
<div class="jit-c mal">
<p class="jit-t">Sin conocer la cadena</p>
<div class="cad"><span>Fábrica de chips<br><small>Asia</small></span><i>→</i><span>Almacén<br><small>Europa</small></span><i class="rota">✕</i><span class="fin">Fábrica<br><small>stock de horas o días</small></span></div>
<p class="jit-r">Un eslabón falla y <b>la fábrica se para</b></p>
<div class="jit-dato"><p class="num">−724,000</p><p class="txt">vehículos fabricados en España en 2021 frente a 2019. La automoción trabajaba just in time y canceló pedidos en 2020.</p></div>
</div>
<div class="jit-c bien">
<p class="jit-t">Conociendo la cadena</p>
<div class="cad"><span>Varios países<br><small>proveedores conocidos</small></span><i>→</i><span>Alternativas<br><small>si uno falla</small></span><i>→</i><span class="fin ok">Fábrica<br><small>con colchón de stock</small></span></div>
<p class="jit-r">Un eslabón falla y <b>se sigue fabricando</b></p>
<div class="jit-dato ok"><p class="num">Toyota</p><p class="txt">Tras el terremoto de 2011 revisó a todos sus proveedores y les pidió stock de chips de 2 a 6 meses. En 2021 siguió fabricando.</p></div>
</div>
</div>
<p class="jit-q">Este proyecto: <b>P1</b> ¿de quién dependemos? · <b>P2</b> ¿hay alternativas fiables?</p>
<p class="source">Fuentes: ANFAC (2022); Reuters (2021), «How Toyota thrives when the chips are down»; Fortune (2021).</p>
</section>
"""

PRODUCTOS = [  # (fichero de imagen, icono, nombre, sector)
    ("movil", "📱", "Móvil", "Telecomunicaciones"),
    ("portatil", "💻", "Portátil", "Informática"),
    ("coche", "🚗", "Coche", "Automoción"),
    ("robot", "🦾", "Robot industrial", "Máquina herramienta"),
    ("televisor", "📺", "Televisor", "Electrodomésticos"),
    ("avion", "✈️", "Avión", "Aeroespacial"),
]


def tarjeta_producto(fichero, icono, nombre, sector):
    src = imagen(fichero)
    visual = f'<img src="{src}" alt="{nombre}">' if src else f'<div class="icon">{icono}</div>'
    return f'<div class="prod">{visual}<p class="name">{nombre}</p><p class="sector">{sector}</p></div>'


CHIPS = f"""
<section class="light with-footer">
<p class="eyebrow">Contexto</p>
<h2>Qué son los chips y dónde están</h2>
<p class="lead">El componente que procesa y guarda la información en casi cualquier aparato electrónico.</p>
<div class="products">{''.join(tarjeta_producto(*p) for p in PRODUCTOS)}</div>
<div class="callout" style="text-align:center; font-family:'Space Grotesk', Arial, sans-serif; font-size:35px; font-weight:700; line-height:1.1; color:#F2994A">6 de cada 10 empresas del sector de los chips en España no los fabrican ni prevén hacerlo: dependemos de importarlos.</div>
<p class="source">Fuentes: AMETIC e ICEX (2023), Mapping of the Spanish Microelectronics Ecosystem; INE, Tablas Input-Output 2022.</p>
</section>
"""

HIPOTESIS = """
<section class="accent preguntas">
<p class="eyebrow">Qué queremos responder</p>
<h2>Con estas cifras nos surgen dos preguntas importantes</h2>
<div class="steps">
<div class="step"><p class="n">P1</p><h3>¿De quién dependemos y cuánto?</h3></div>
<div class="step"><p class="n">P2</p><h3>¿Hay proveedores alternativos y fiables?</h3></div>
</div>
</section>
"""

DATOS = """
<section class="light fuentes">
<p class="eyebrow">Datos</p>
<h2>Tres fuentes oficiales</h2>
<div class="srcs">
<div class="s"><p class="t">Datacomex</p><p class="org">Secretaría de Estado de Comercio</p><p>De qué país vienen los chips (país de origen). <b style="color:#F7F6F2">Fuente principal.</b></p><p class="per">Mensual · enero 2015 – agosto 2026</p></div>
<div class="s"><p class="t">Eurostat Comext</p><p class="org">Comisión Europea</p><p>Desde qué país se envían (país de expedición). Sirve para comparar y validar.</p><p class="per">Mensual · enero 2015 – agosto 2026</p></div>
<div class="s"><p class="t">INE</p><p class="org">Tabla Input-Output 2022</p><p>Qué sectores usan la electrónica importada.</p><p class="per">Anual · 2022 (último publicado)</p></div>
</div>
<p class="meta" style="font-weight:700; text-align:center">56,947 filas · 140 meses · 200 países de origen · 19 códigos de producto</p>
</section>
"""

# Muestra de las tres fuentes tal cual llegan (datos/raw), con filas reales
FILAS_DATACOMEX = [("Enero de 2015", "001", "854110"), ("Julio de 2017", "005", "854232"),
                   ("Marzo de 2021", "720", "854231"), ("Junio de 2025", "736", "854231")]
FILAS_COMEXT = [("2015-01", "AT", "854110"), ("2021-03", "CN", "854231"),
                ("2023-10", "WORLD", "854231"), ("2024-12", "DE", "854130")]
FILAS_TIO = [9, 10, 25]          # filas del Excel: productos 1, 2 y 17 (informáticos y electrónicos)


def _fila(valores, marcar=()):
    return "<tr>" + "".join(f'<td class="marca">{v}</td>' if i in marcar else f"<td>{v}</td>"
                            for i, v in enumerate(valores)) + "</tr>"


def _corta(texto, n):
    texto = str(texto)
    return texto if len(texto) <= n else texto[:n].rstrip() + "…"


def muestra_html():
    """Unas filas reales de cada fuente, tal cual están en datos/raw (sin limpiar)."""
    import pandas as pd
    raw = Path(__file__).resolve().parent.parent / "datos" / "raw"
    try:
        dc = pd.read_csv(raw / "datacomex_api_import_origen_mensual.csv", dtype=str, keep_default_na=False)
        ce = pd.read_csv(raw / "comext_es_import_mensual.csv", dtype=str, keep_default_na=False)
        tio = pd.read_excel(raw / "cne_tio_22.xlsx", sheet_name="Tabla3", header=None)
    except Exception as e:  # si falta algún fichero, la diapositiva lo dice en vez de romper la app
        return f'<section class="light"><h2>Así llegan los datos</h2><p class="lead">No se han podido leer: {e}</p></section>'

    col_dc = list(dc.columns)       # todas las columnas, tal cual llegan
    filas_dc = ""
    for periodo, pais, taric in FILAS_DATACOMEX:
        f = dc[(dc["periodo"] == periodo) & (dc["id_pais"] == pais) & (dc["taric"] == taric)]
        if not f.empty:
            v = f.iloc[0]
            filas_dc += _fila([v[c] for c in col_dc])

    col_ce = list(ce.columns)       # todas las columnas, tal cual llegan
    filas_ce = ""
    for periodo, socio, producto in FILAS_COMEXT:
        f = ce[(ce["periodo"] == periodo) & (ce["partner"] == socio) & (ce["product"] == producto)]
        if not f.empty:
            v = f.iloc[0]
            filas_ce += _fila([v[c] for c in col_ce])

    cols_tio = list(range(2, 7))     # columnas de los 5 primeros productos
    cab_tio = "<tr><th></th>" + "".join(f"<th>{_corta(tio.iat[7, c], 16)}</th>" for c in cols_tio) + "<th>…</th></tr>"
    filas_tio = "".join(_fila([_corta(tio.iat[r, 1], 34)] + [tio.iat[r, c] for c in cols_tio] + ["…"]) for r in FILAS_TIO)

    cab = lambda cols: "<tr>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    return f"""
<section class="light">
<p class="eyebrow">Datos</p>
<h2>Así llegan los datos</h2>
<p class="tabla-t">Datacomex <span>· API · un registro por mes, país de origen y código</span></p>
<table class="muestra">{cab(col_dc)}{filas_dc}</table>
<p class="tabla-t">Eurostat Comext <span>· API · país de expedición; incluye agregados como WORLD</span></p>
<table class="muestra">{cab(col_ce)}{filas_ce}</table>
<p class="tabla-t">INE · Tabla Input-Output 2022 <span>· Excel · matriz de productos × sectores, millones de €</span></p>
<table class="muestra">{cab_tio}{filas_tio}</table>
</section>
"""


MUESTRA = muestra_html()

def modelo_html():
    """Esquema en estrella con cifras reales, comprobación de integridad y muestra de los datos limpios."""
    import pandas as pd
    base = Path(__file__).resolve().parent.parent / "datos"
    try:
        lee = lambda n: pd.read_csv(base / "procesados" / f"{n}.csv", dtype={"id_pais": str, "codigo": str},
                                    keep_default_na=False, na_values=[""])
        h, df, dp, dpr = lee("hechos_origen"), lee("dim_fecha"), lee("dim_pais_origen"), lee("dim_producto")
        bruto = pd.read_csv(base / "raw" / "datacomex_api_import_origen_mensual.csv", dtype=str, keep_default_na=False)
    except Exception as e:
        error = f'<section class="light"><h2>Modelo de datos</h2><p class="lead">No se han podido leer: {e}</p></section>'
        return error, error

    # Comprobación de integridad, calculada en el momento
    duplicadas = int(h.duplicated(["fecha", "id_pais", "codigo"]).sum())
    huerfanas = int((~h["fecha"].isin(df["fecha"])).sum() + (~h["id_pais"].isin(dp["id_pais"])).sum()
                    + (~h["codigo"].isin(dpr["codigo"])).sum())
    total_bruto = pd.to_numeric(bruto["euros"].str.replace(".", "", regex=False).str.replace(",", ".", regex=False)).sum()
    mismo_valor = abs(total_bruto - h["valor_eur"].sum()) < 1

    caja = lambda clase, nombre, filas, lineas: (
        f'<div class="tb {clase}"><p class="n">{nombre}</p><p class="f">{filas:,} filas</p>'
        + "".join(f"<p>{l}</p>" for l in lineas) + "</div>")
    estrella = (
        caja("", "dim_fecha", len(df), ["🔑 fecha", "anio · mes · trimestre"])
        + '<div class="une"></div>'
        + caja("hecho", "hechos_origen", len(h), ["🔑 fecha + id_pais + codigo", "valor_eur · peso_kg · eur_kg",
                                                 "booleanas: peso_anomalo,", "dato_provisional…"])
        + '<div class="une"></div>'
        + caja("", "dim_pais_origen", len(dp), ["🔑 id_pais", "pais · ue · region"])
        + '<div class="une"></div>'
        + caja("", "dim_producto", len(dpr), ["🔑 codigo", "descripcion · familia · bloque"]))

    # Muestra: las mismas filas de la diapositiva «Así llegan los datos», ya limpias y unidas a sus dimensiones
    m = (h.merge(dp[["id_pais", "pais", "region"]], on="id_pais").merge(dpr[["codigo", "bloque"]], on="codigo"))
    claves = [("2015-01-01", "001", "854110"), ("2017-07-01", "005", "854232"),
              ("2021-03-01", "720", "854231"), ("2025-06-01", "736", "854231")]
    cols = ["fecha", "pais", "region", "codigo", "bloque", "valor_eur", "peso_kg_serie", "eur_kg", "peso_anomalo",
            "dato_provisional"]
    num = lambda v: "" if v != v else f"{v:,.2f}"          # v != v → NaN (vacío)
    filas = ""
    for fecha, pais, codigo in claves:
        f = m[(m["fecha"] == fecha) & (m["id_pais"] == pais) & (m["codigo"] == codigo)]
        if f.empty:
            continue
        v = f.iloc[0]
        filas += "<tr>" + "".join(f"<td>{num(v[c]) if c in ('valor_eur', 'peso_kg_serie', 'eur_kg') else v[c]}</td>"
                                  for c in cols) + "</tr>"
    cab = "<tr>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    ok = lambda b: "✔" if b else "✘"
    modelo = f"""
<section class="light">
<p class="eyebrow">Modelo de datos · con Python</p>
<h2>Modelo relacional: esquema en estrella</h2>
<div class="estrella">{estrella}</div>
<ul class="res-mod">
<li>Se realiza con <b>pandas</b> → 13 tareas de limpieza (<code>2_modelo_datos</code>).</li>
<li><b>Tabla de hechos:</b> una fila por mes × país × código, con las medidas (valor y peso) y las columnas booleanas (True/False).</li>
<li><b>Dimensiones:</b> fecha, país y producto; cada atributo se guarda una sola vez.</li>
<li>Se unen por sus <b>claves</b> (fecha, id_pais y codigo) con <code>merge</code>.</li>
</ul>
</section>
"""
    limpios = f"""
<section class="light compacta dl">
<p class="eyebrow">Modelo de datos · con Python</p>
<h2>Así quedan los datos</h2>
<p class="tabla-t">Datos limpios <span>(fuente: Datacomex · merge de hechos_origen con dim_pais_origen y dim_producto)</span></p>
<table class="muestra">{cab}{filas}</table>
<div class="dl2">
<div class="norm2" style="margin-top:0"><p class="nt">Estandarización de formatos <span>(tareas 4 y 5) · la fila de Francia</span></p>
<table class="ab">
<tr><th></th><th>periodo → fecha</th><th>euros → valor_eur</th><th>kilos → peso_kg</th></tr>
<tr><td class="et">Así llegó</td><td>"Enero de 2015"</td><td>"31382,39"</td><td>"4221,461"</td></tr>
<tr class="ok"><td class="et">Así queda</td><td>2015-01-01</td><td>31,382.39</td><td>4,221.46</td></tr>
</table>
</div>
<div class="norm2" style="margin-top:0"><p class="nt">Columnas calculadas <span>(a partir de los códigos y otras columnas)</span></p>
<div class="vars">
<p><code>bloque</code> ← código: familia 854140 = fotovoltaica y LED <span>(t. 9)</span></p>
<p><code>region</code> ← id_pais: UE27 · Asia 600–799 · resto <span>(t. 7)</span></p>
<p><code>tipo_socio</code> ← id_pais: 952 y 958–960 = no especificado <span>(t. 6)</span></p>
<p><code>dato_provisional</code> ← mensaje <span>(t. 8)</span></p>
<p><code>peso_anomalo</code> ← criterio con la mediana <span>(t. 10)</span></p>
<p><code>eur_kg</code> ← valor ÷ peso, solo filas válidas <span>(t. 11)</span></p>
</div>
</div>
</div>
</section>
"""
    return modelo, limpios


MODELO, DATOS_LIMPIOS = modelo_html()

HALLAZGOS = """
<section class="dark hall2">
<p class="eyebrow" style="color:#F2994A">Hallazgos de la exploración</p>
<h2>De lo que vimos a lo que decidimos</h2>
<div class="h2t">
<div class="h2h">Lo que vimos</div><div class="h2h"></div><div class="h2h">Qué decidí</div><div class="h2h"></div><div class="h2h">Para qué</div>
<div class="h2v"><span class="h2n">94.05 %</span>de los kg son paneles solares y LED</div><div class="h2a">→</div>
<div class="h2d">Separarlos por su código</div><div class="h2a">→</div><div class="h2p">Estudiar solo chips</div>
<div class="h2v"><span class="h2n">+96.49 % · +270.10 %</span>en valor y en kg de 2020 a 2022</div><div class="h2a">→</div>
<div class="h2d">Comparar antes y después de la crisis; en proveedores, 2023–2025, sin el acopio</div><div class="h2a">→</div><div class="h2p">P1 y P2</div>
<div class="h2v"><span class="h2n">11 filas</span>con pesos imposibles</div><div class="h2a">→</div>
<div class="h2d">Detectarlas con la mediana y marcarlas con una columna booleana, sin borrar la fila</div><div class="h2a">→</div><div class="h2p">P2 (kg)</div>
<div class="h2v"><span class="h2n">37.78 % → 26.67 %</span>Alemania envía, Asia fabrica</div><div class="h2a">→</div>
<div class="h2d">Medir por país de origen (Datacomex)</div><div class="h2a">→</div><div class="h2p">P1</div>
</div>
</section>
"""

P1 = """
<section class="light compacta">
<p class="eyebrow">Resolvemos las preguntas</p>
<p class="preg"><span>P1 ·</span> ¿De quién dependemos y cuánto?</p>
<table class="metodo">
<tr><th>Método</th><th>Qué es</th><th>Resultado (2015–2025)</th></tr>
<tr><td>HHI</td><td>Suma de las cuotas (%) de cada país al cuadrado, de 0 a 10,000. Baja &lt; 1,500 · moderada 1,500–1,800 · alta 1,800–2,500 · muy alta &gt; 2,500.</td><td>Por origen: <b>1,290.03 (baja)</b>. Por expedición: 1,796.59 (moderada, casi alta).</td></tr>
<tr><td>CR3</td><td>Cuota de los 3 primeros países.</td><td><b>55.48 %</b>: Alemania 26.51 %, Países Bajos 14.66 % y China 14.30 %.</td></tr>
<tr><td>Proveedores equivalentes</td><td>10,000 ÷ HHI: como si comprara a N países del mismo tamaño.</td><td><b>7.75</b> por origen; 5.57 por expedición.</td></tr>
<tr><td>ABC (Pareto)</td><td>Cuántos países explican el 80 % del valor.</td><td><b>8 de 188 países</b> concentran el 80.70 %; cuatro son asiáticos.</td></tr>
<tr><td>U de Mann-Whitney</td><td>Prueba si la cuota de Asia es mayor después de la crisis (2022–2025 frente a 2015–2021).</td><td>Sí: mediana mensual del <b>29.78 % al 40.56 %</b> (p = 2.26 × 10⁻²⁰).</td></tr>
</table>
<div class="respuesta"><b>Respuesta:</b> compramos a pocos países, pero ninguno domina (concentración baja por origen). Lo que sí ha crecido, y de forma significativa, es la dependencia de <b>Asia</b>.</div>
</section>
"""

P1_HHI_CR3 = """
<section class="light compacta p1g" style="padding: 64px 60px 48px">
<p class="eyebrow">Resolvemos las preguntas</p>
<p class="preg"><span>P1 ·</span> ¿De quién dependemos y cuánto?</p>
<div class="p1g-cuerpo">
<div class="p1g-graf">
<p class="p1g-tag"><b>HHI por año (gráfico de líneas)</b><span><span class="fuente">Fuente: Datacomex y Comext</span>📓 3_analisis · Paso 1</span></p>
__GRAF_HHI__
<div class="p1g-escala"><b>Escala del HHI:</b>
<span style="background:#E9E6DD">baja &lt; 1,500</span><span style="background:#F6C79D">moderada 1,500–1,800</span><span style="background:#F2994A">alta 1,800–2,500</span><span style="background:#B4530F; color:#F7F6F2">muy alta &gt; 2,500</span></div>
</div>
<div class="p1g-der">
<div class="p1g-caja">
<p class="nm">Índice HHI <span style="font-size:22px; font-weight:400; color:#5B6478">(Herfindahl-Hirschman)</span></p>
<p class="form">HHI = <i>s</i><sub>1</sub><sup>2</sup> + <i>s</i><sub>2</sub><sup>2</sup> + … + <i>s</i><sub>n</sub><sup>2</sup></p>
<p class="nota"><i>s</i> = cuota (%) de cada país en el valor importado.<br>Va de 0 (compras muy repartidas) a 10,000 (todo a un solo país).</p>
<div class="hhi2">
<div><p class="et" style="color:#1F77B4">Origen</p><p class="v" style="color:#1F77B4">1,290.03</p><p class="n">baja</p></div>
<div><p class="et" style="color:#FF7F0E">Expedición</p><p class="v" style="color:#FF7F0E">1,796.59</p><p class="n">moderada</p></div>
</div>
</div>
<div class="p1g-caja">
<p class="nm">Índice CR3</p>
<p class="form">CR3 = <i>s</i><sub>1</sub> + <i>s</i><sub>2</sub> + <i>s</i><sub>3</sub></p>
<p class="nota"><i>s</i> = cuota (%) de los 3 primeros países, ordenados de mayor a menor</p>
<table class="cr3t">
<tr class="cab"><td></td><td style="color:#1F77B4">Origen</td><td></td><td style="color:#FF7F0E">Expedición</td><td></td></tr>
<tr class="top"><td>1</td><td>Alemania</td><td>26.51 %</td><td>Alemania</td><td>37.16 %</td></tr>
<tr class="top"><td>2</td><td>Países Bajos</td><td>14.66 %</td><td>Países Bajos</td><td>15.33 %</td></tr>
<tr class="top"><td>3</td><td>China</td><td>14.30 %</td><td>Japón</td><td>6.87 %</td></tr>
</table>
<div class="hhi2">
<div><p class="et" style="color:#1F77B4">Origen</p><p class="v" style="color:#1F77B4">55.48 %</p></div>
<div><p class="et" style="color:#FF7F0E">Expedición</p><p class="v" style="color:#FF7F0E">59.37 %</p></div>
</div>
</div>
</div>
</div>
</section>
"""
_graf_hhi = imagen("analisis/hhi_por_anio")
P1_HHI_CR3 = P1_HHI_CR3.replace("__GRAF_HHI__", f'<img src="{_graf_hhi}" class="p1g-img">' if _graf_hhi
                                else '<p class="sep2-falta">Falta la imagen del HHI</p>')

P2_MODELOS = """
<section class="light p2v">
<p class="eyebrow">Anexo · Línea futura · Modelos individuales</p>
<p class="tit">Tres enfoques: lógica, encaje y cálculo</p>
<div class="cards3">
<div class="card"><div class="cab"><p class="nm">Seasonal naive</p><p class="ms">1.54</p></div>
<p class="fm">ŷ<sub>t</sub> = y<sub>t−12</sub></p>
<p class="tx"><b>Qué es:</b> repite exactamente el dato del mismo mes del año anterior.</p>
<p class="tx"><b>Por qué encaja:</b> es la referencia (<i>benchmark</i>): recoge la estacionalidad sin calcular nada y es lo que hacen muchas empresas.</p></div>
<div class="card"><div class="cab"><p class="nm">Holt-Winters</p><p class="ms">1.39</p></div>
<p class="fm">ŷ = nivel + tendencia + ciclo</p>
<p class="tx"><b>Qué es:</b> método clásico de series temporales, en logaritmos y con tendencia amortiguada (ciclo de 12 meses).</p>
<p class="tx"><b>Por qué encaja:</b> ideal para series cortas con ciclos anuales marcados y crecimiento suavizado.</p></div>
<div class="card"><div class="cab"><p class="nm">XGBoost</p><p class="ms">1.47</p></div>
<p class="fm" style="font-size:19px; white-space:nowrap">ŷ<sub>t</sub> = f(retardos 1, 2, 3, 6, 12, mes)</p>
<p class="tx"><b>Qué es:</b> machine learning con árboles de decisión que predice mes a mes usando los meses anteriores.</p>
<p class="tx"><b>Por qué encaja:</b> detecta relaciones no lineales, aunque sufre al tener solo unos 120 meses de datos.</p></div>
</div>
<p class="pie3">ⓘ <b>Diagnóstico:</b> Holt-Winters es el mejor de los tres en las pruebas (1.39), pero se queda corto en 2026 (−25.14 %). El número de cada tarjeta es su MASE.</p>
</section>
"""

P2_MODELOS_B = """
<section class="light p2v">
<p class="eyebrow">Anexo · Línea futura · La solución elegida</p>
<p class="tit">La combinación de los tres logra el menor error</p>
<div class="barras">
<div class="top"><p>Comparativa del error en las pruebas (MASE — menor es mejor)</p><p class="f">ŷ = (Naive + Holt-Winters + XGBoost) ÷ 3</p></div>
<div class="barra-f"><p class="n">Seasonal naive</p><div class="fondo"><div style="width:96.2%; background:#8E9BB0"></div></div><p class="v">1.54</p></div><div class="barra-f"><p class="n">XGBoost</p><div class="fondo"><div style="width:91.9%; background:#5B6B85"></div></div><p class="v">1.47</p></div><div class="barra-f"><p class="n">Holt-Winters</p><div class="fondo"><div style="width:86.9%; background:#2A3550"></div></div><p class="v">1.39</p></div><div class="barra-f el"><p class="n">★ Combinación</p><div class="fondo"><div style="width:82.5%; background:#B4530F"></div></div><p class="v">1.32</p></div>
</div>
<div class="final"><div class="msj"><p style="margin:0"><b style="color:#F2994A">¿El machine learning mejora a los clásicos? No:</b> XGBoost (1.47) no supera a Holt-Winters (1.39). <b>La combinación</b> compensa los errores de los tres y logra un <b>MASE de 0.30 en 2026</b>, el mejor.</p></div>
<div class="tot"><p class="l">PREVISIÓN TOTAL 2026</p><p class="n">16.07 M kg</p></div></div>
</section>
"""

P2_MASE = """
<section class="light p2v">
<p class="eyebrow">Anexo · Línea futura · Previsión de la demanda</p>
<p class="tit">¿Podemos predecir la demanda?</p>
<div class="cards2">
<div class="card"><div class="ico"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14213D" stroke-width="2"><rect x="6" y="6" width="12" height="12" rx="1"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg></div><p class="et">1. ¿Qué predecimos?</p><p class="gr">Kg de chips importados</p>
<p class="tx">Serie mensual (2015–2025) con estacionalidad: cada mes del año se parece al mismo mes de otros años.</p></div>
<div class="card osc"><div class="ico"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#F2994A" stroke-width="2"><path d="M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/></svg></div><p class="et">2. ¿Cómo medimos el acierto? (MASE)</p><p class="gr">Error modelo ÷ Error año pasado</p>
<p class="tx"><b>MASE</b> = error absoluto medio <b>escalado</b>: lo que se equivoca el modelo, dividido entre lo que se equivoca repetir el año anterior.</p>
<p class="tx" style="margin-top:10px"><b>Menor es mejor:</b> &lt; 1.00 significa superar la estrategia básica de repetir el año anterior. Permite comparar modelos con un número sin unidades.</p></div>
</div>
<p class="pie3">🔍 <b>3. ¿Cómo lo probamos?</b> En 9 pruebas históricas a 12 meses (2022–2024) y con los datos reales de enero–agosto de 2026.</p>
</section>
"""

P3_METODOS = """
<section class="light p2v">
<p class="eyebrow">Resolvemos las preguntas · P3</p>
<p class="tit">¿Hay proveedores alternativos y fiables?</p>
<div class="cards3">
<div class="card"><div class="cab"><p class="nm">Matriz ABC-XYZ</p><p class="ms">24</p></div>
<p class="fm">ABC (valor €) × XYZ (estabilidad)</p>
<p class="tx"><b>Qué es:</b> la clasificación clásica de supply chain: cruza la importancia de cada país (ABC) con lo estable que es lo que envía (XYZ, variación de los kg mensuales).</p>
<p class="tx"><b>Por qué encaja:</b> selecciona candidatos con peso y regularidad: <b>24</b> países (A + B + CY). China es AZ: importante pero irregular (crítico).</p></div>
<div class="card"><div class="cab"><p class="nm">Puntuación</p><p class="ms">0–100</p></div>
<p class="fm">25 % volumen · 25 % estabilidad<br>25 % coste · 25 % riesgo</p>
<p class="tx"><b>Qué es:</b> evaluación de proveedores con varios criterios del mismo peso, no solo el precio.</p>
<p class="tx"><b>Por qué encaja:</b> ordena los 24 candidatos. Los primeros: Países Bajos (90.63) y Alemania (86.46).</p></div>
<div class="card"><div class="cab"><p class="nm">Reparto con topes</p><p class="ms">40 % · 15 %</p></div>
<p class="fm">kg de cada país ∝ su puntuación</p>
<p class="tx"><b>Qué es:</b> repartir los 16.07 M kg previstos para 2026 entre los candidatos, en proporción a su puntuación.</p>
<p class="tx"><b>Por qué encaja:</b> diversificar frente a interrupciones: ningún país pasa del 40 %, Asia como máximo el 15 %, y a nadie se le pide más de lo que ya envía.</p></div>
</div>
<p class="pie3">ⓘ <b>Datos:</b> Datacomex por país de origen, 2023–2025 (sin 2022, el año del acopio). La demanda a repartir es la previsión de P2.</p>
</section>
"""

P3_OBJETIVO = """
<section class="light p2v">
<p class="eyebrow">Resolvemos las preguntas</p>
<p class="tit"><span style="color:#F2994A">P2 ·</span> ¿Hay proveedores alternativos y fiables?</p>
<div class="cards2" style="margin-top:44px">
<div class="card"><p class="et">Objetivo</p><p class="gr" style="font-size:40px">A quién comprar y cuánto a cada uno</p>
<p class="tx">Repartir la demanda entre más países para <b>reducir el riesgo de ruptura</b>, sin disparar el coste.</p></div>
<div class="card osc"><p class="et">Con qué datos</p><p class="gr" style="font-size:34px; font-family:'Space Grotesk', Arial, sans-serif">146 países · 2023–2025</p>
<p class="tx">Datacomex por país de origen, sin 2022 (el año del acopio). Demanda a repartir: <b>17.02 M kg</b>, lo que España importó en 2025.</p></div>
</div>
<div class="flujo">
<div class="pa"><p class="n">Paso 1</p><p class="t">Segmentar</p><p class="d">Matriz ABC-XYZ: quién es importante y quién es estable.</p></div>
<p class="fl">→</p>
<div class="pa"><p class="n">Paso 2</p><p class="t">Puntuar</p><p class="d">Ordenar a los candidatos con 4 criterios.</p></div>
<p class="fl">→</p>
<div class="pa"><p class="n">Paso 3</p><p class="t">Repartir</p><p class="d">Asignar los kg con topes para no depender de nadie.</p></div>
</div>
</section>
"""


def matriz_html():
    """Paso 1: la matriz ABC-XYZ como una cuadrícula, con las casillas candidatas resaltadas."""
    import pandas as pd
    try:
        prov = pd.read_csv(Path(__file__).resolve().parent.parent / "datos" / "procesados" / "proveedores_puntuados.csv",
                           keep_default_na=False, na_values=[""]).sort_values("valor_eur", ascending=False)
    except Exception as e:
        return f'<section class="light"><h2>Matriz ABC-XYZ</h2><p class="lead">No se han podido leer los datos: {e}</p></section>'
    candidatas = {"AX", "AY", "AZ", "BX", "BY", "BZ", "CY"}
    celdas = ""
    cab_x = {"X": "≤ 50 %", "Y": "50–100 %", "Z": "&gt; 100 %"}
    cab_a = {"A": "80 % del valor", "B": "hasta el 95 %", "C": "el resto"}
    celdas += '<div class="h"></div>' + "".join(
        f'<div class="h">{x}<span>{"estable" if x == "X" else "variable" if x == "Y" else "irregular"} · CV {cab_x[x]}</span></div>'
        for x in "XYZ")
    for a in "ABC":
        celdas += f'<div class="h">{a}<span>{cab_a[a]}</span></div>'
        for x in "XYZ":
            g = prov[(prov["clase_abc"] == a) & (prov["clase_xyz"] == x)]
            si = (a + x) in candidatas and len(g) > 0
            ejemplos = ", ".join(g["pais"].head(3)) + ("…" if len(g) > 3 else "")
            celdas += (f'<div class="cel{" si" if si else ""}"><p class="k">{a}{x}</p><p class="nn">{len(g)}</p>'
                       f'<p class="e">{ejemplos if len(g) else "ningún país"}</p></div>')
    n_cand = int(prov["candidato"].sum())
    n_cz = int(((prov["clase_abc"] == "C") & (prov["clase_xyz"] == "Z")).sum())
    return f"""
<section class="light compacta">
<p class="eyebrow">Resolvemos las preguntas · Paso 1 · Segmentar</p>
<p class="preg p2q"><span>P2 ·</span> ¿Hay proveedores alternativos y fiables?</p>
<p class="metodo2">Matriz ABC-XYZ: ¿quién importa y quién es fiable?</p>
<div class="mx llena">
<div class="mx-grid">{celdas}</div>
<div class="mx-exp">
<p><b>ABC (importancia):</b> se ordenan los países por el valor (€) que envían. A = los que suman el primer 80 %, B = hasta el 95 %, C = el resto.</p>
<p><b>XYZ (estabilidad):</b> cuánto varían los kg que envían cada mes (coeficiente de variación, CV). X = estable, Y = variable, Z = irregular.</p>
<p style="font-size:20px; color:#5B6478">Herramienta clásica de supply chain para artículos, adaptada a países. Umbrales del CV adaptados a importaciones mensuales.</p>
</div>
</div>
<div class="decision"><b>Decisión:</b> candidatos = A + B + CY = <b>{n_cand} países</b> (en naranja). Los {n_cz} CZ quedan fuera: envían muy poco y de forma esporádica, no son fiables. China es AZ: importante pero irregular (crítico).</div>
</section>
"""


P3_MATRIZ = matriz_html()


def puntuacion_html():
    """Paso 2: los cuatro criterios y el ranking de los 10 primeros candidatos."""
    import pandas as pd
    try:
        prov = pd.read_csv(Path(__file__).resolve().parent.parent / "datos" / "procesados" / "proveedores_puntuados.csv",
                           keep_default_na=False, na_values=[""])
    except Exception as e:
        return f'<section class="light"><h2>Puntuación</h2><p class="lead">No se han podido leer los datos: {e}</p></section>'
    c = prov[prov["candidato"]].sort_values("puntuacion", ascending=False)
    color = {"UE": "#14213D", "Asia": "#F2994A", "resto": "#9AA5B8"}
    filas_html = [
        f'<div class="fila"><span>{int(r.posicion)}</span><span>{r.pais}</span>'
        f'<div class="bar" style="width:{r.puntuacion:.1f}%; background:{color.get(r.region, "#9AA5B8")}"></div>'
        f'<span class="v">{r.puntuacion:.2f}</span></div>' for r in c.itertuples()]
    mitad = (len(filas_html) + 1) // 2
    filas = ('<div class="cols">'
             f'<div>{"".join(filas_html[:mitad])}</div><div>{"".join(filas_html[mitad:])}</div></div>')
    return f"""
<section class="light compacta">
<p class="eyebrow">Resolvemos las preguntas · Paso 2 · Puntuar</p>
<p class="preg p2q"><span>P2 ·</span> ¿Hay proveedores alternativos y fiables?</p>
<p class="metodo2">Puntuación de los 24 candidatos: 4 criterios, 25 % cada uno</p>
<div class="mx llena" style="grid-template-columns: 0.9fr 1.3fr">
<div>
<div class="crit">
<div><p class="c">Volumen · 25 %</p><p>Más kg al mes: puede asumir más demanda.</p></div>
<div><p class="c">Estabilidad · 25 %</p><p>Menos variación (CV): envía de forma regular.</p></div>
<div><p class="c">Coste · 25 %</p><p>Menos €/kg mediano: más barato.</p></div>
<div><p class="c">Riesgo · 25 %</p><p>Región: UE = 1, resto = 0.5, Asia = 0.</p></div>
</div>
<p style="font-size:21px; color:#3D4A63; margin:14px 0">Cada criterio se pasa a percentil (0–1) dentro de los candidatos y se suma con su peso: puntuación de 0 a 100.</p>
</div>
<div class="rank rank24"><p style="font-weight:700; font-size:22px; color:#14213D; margin:0 0 6px">Los {len(c)} candidatos (UE azul · Asia naranja · resto gris)</p>{filas}</div>
</div>
<div class="decision"><b>Decisión:</b> pesos iguales, porque ningún criterio es más importante que otro sin datos de una empresa real. Es transparente y se puede cambiar.</div>
</section>
"""


P3_PUNTUACION = puntuacion_html()


def dilema_html():
    """Paso final: escenarios con distintos topes para Asia y la decisión (escenarios_asia.csv)."""
    import pandas as pd
    try:
        e = pd.read_csv(Path(__file__).resolve().parent.parent / "datos" / "procesados" / "escenarios_asia.csv")
    except Exception as ex:
        return f'<section class="light"><h2>El dilema</h2><p class="lead">No se han podido leer los datos: {ex}</p></section>'
    nombres = {"situación actual": "Hoy (sin reparto)", "sin tope para Asia": "Reparto sin tope para Asia",
              "sin tope para Asia (paso 8)": "Reparto sin tope para Asia"}
    filas = "".join(
        f'<tr class="{"el" if r.escenario == "Asia ≤ 15 %" else ""}"><td>{nombres.get(r.escenario, r.escenario)}'
        f'{" ★" if r.escenario == "Asia ≤ 15 %" else ""}</td><td>{r._3:.2f} %</td><td>{r.pais_max} {r.cuota_max_kg_:.2f} %</td>'
        f'<td>{r.hhi_kg:,.2f}</td><td>{r.coste_frente_a_hoy_:+.2f} %</td></tr>'
        for r in e.rename(columns={"cuota_max_kg_%": "cuota_max_kg_", "coste_frente_a_hoy_%": "coste_frente_a_hoy_"}).itertuples())
    fila = lambda n: e.loc[e["escenario"] == n].iloc[0]
    hoy, f15, f5 = fila("situación actual"), fila("Asia ≤ 15 %"), fila("Asia ≤ 5 %")
    return f"""
<section class="light compacta">
<p class="eyebrow">P2 · El dilema y la decisión</p>
<p class="preg">Reducir Asia <span>concentra en Alemania</span></p>
<table class="esc"><tr><th>Escenario</th><th>Asia (% kg)</th><th>País con más kg</th><th>HHI en kg</th><th>Coste frente a hoy</th></tr>{filas}</table>
<div class="final" style="margin-top:28px">
<div class="msj"><p style="margin:0"><b style="color:#F2994A">Decisión: Asia ≤ 15 %.</b> Es el compromiso: Asia baja del {hoy["asia_kg_%"]:.2f} % al {f15["asia_kg_%"]:.2f} % de los kg y ningún país pasa del 40 %, aunque Alemania sube al {f15["cuota_max_kg_%"]:.2f} % y el HHI queda justo en el límite de concentración alta ({f15["hhi_kg"]:,.2f}). Con menos Asia ni siquiera se cubre toda la demanda: con Asia ≤ 5 % solo el {f5["cubierto_%"]:.2f} %.</p></div>
</div>
<div class="decision" style="margin-top:18px"><b>Respuesta a P2:</b> sí hay alternativas, pero son pequeñas: falta capacidad de fabricación fuera de Asia, que es lo que buscan el PERTE Chip y la Chips Act. Diversificar cuesta un {f15["coste_frente_a_hoy_%"]:.2f} % más.</div>
</section>
"""


P3_DILEMA = dilema_html()

EDA = """
<section class="light">
<p class="eyebrow">Exploración de los datos (EDA) · con Python</p>
<h2>Antes de analizar: ¿qué encontramos?</h2>
<table class="eda">
<tr><th>Qué miré</th><th>Qué encontré</th><th>Qué decidí</th></tr>
<tr><td>Nulos y duplicados</td><td>0 nulos y 0 duplicados</td><td>Nada que corregir</td></tr>
<tr><td>Unidades (piezas)</td><td>Columna vacía al 100 %</td><td>El kg es la única medida de cantidad</td></tr>
<tr><td>Socios comerciales</td><td>26 % de las filas son agregados (WORLD, EXT_…)</td><td>Separarlos para no contar dos veces</td></tr>
<tr><td>Códigos de producto</td><td>Cambio de nomenclatura en 2022, sin salto</td><td>Familias armonizadas</td></tr>
<tr><td>Peso de cada código</td><td>Fotovoltaica y LED: 56 % del valor y 94 % de los kg</td><td>Analizar solo chips</td></tr>
<tr><td>Pesos imposibles</td><td>30.4 M kg a 0.14 €/kg (Alemania, dic. 2024)</td><td>Columna booleana; no se borra ninguna fila</td></tr>
<tr><td>Estacionalidad</td><td>Agosto, ~19 % por debajo de la media</td><td>Modelos con estacionalidad</td></tr>
<tr><td>Expedición frente a origen</td><td>Alemania 37.8 % → 26.7 %; China 6.8 % → 14.0 %</td><td>Datacomex (origen) como fuente principal</td></tr>
</table>
</section>
"""

SEPARACION = """
<section class="light sep2">
<p class="eyebrow">Exploración de los datos (EDA) · con Python</p>
<h2>Antes de analizar: ¿qué encontramos?</h2>
<div class="sep2-cuerpo">
<div class="sep2-graf"><p class="sep2-tag"><span class="fuente">Fuente: Comext</span> 📓 1_eda · Paso 5 · los 19 códigos agrupados por familia</p>__GRAF_CODIGOS__</div>
<div class="sep2-pasos">
<div class="sep2-paso"><div><p class="t">19 códigos del Sistema Armonizado</p><p class="d">Los productos clasificados como semiconductores en la nomenclatura de aduanas: partidas <b>8541</b> y <b>8542</b>.</p></div></div>
<div class="sep2-paso fv"><div><p class="t">Lo que encontramos</p><p class="d">Dentro de la 8541, la familia <b>854140</b> son <b>paneles solares y LED</b>. En peso, solo los paneles son el <b>67.25 %</b>, y las 5 barras naranjas suman el <b>94.05 %</b> de los kg.</p></div></div>
<div class="sep2-paso"><div><p class="t">Lo que hicimos</p><p class="d">Separamos la familia <b>por su código</b> (854140 y sus 4 códigos nuevos de 2022) y nos quedamos con los <b>14 códigos de chips</b>.</p></div></div>
<div class="codigo sep2-code">FAMILIA_FV = [<span class="k">"854140", "854141", "854142",
              "854143", "854149"</span>]
d["bloque"] = np.where(d["product"].isin(FAMILIA_FV),
                       <span class="k">"optoelectronica_fv"</span>, <span class="k">"chips"</span>)</div>
</div>
</div>
</section>
"""

_graf_codigos = imagen("eda/eda_paso5_codigos")       # gráfico del notebook 1_eda (Paso 5)
SEPARACION = SEPARACION.replace("__GRAF_CODIGOS__", f'<img src="{_graf_codigos}" class="sep2-img">' if _graf_codigos
                                else '<p class="sep2-falta">Falta el gráfico: ejecuta en 1_eda la celda «los 19 códigos '
                                     'agrupados por familia» y guarda el notebook.</p>')

METODOS = """
<section class="tone dm">
<p class="eyebrow">Métodos</p>
<h2>Cómo respondemos cada pregunta</h2>
<div class="tools"><p class="label">Python:</p><p class="tag">pandas</p><p class="tag">NumPy</p><p class="tag">SciPy</p><p class="tag">statsmodels</p><p class="tag">scikit-learn</p><p class="tag">XGBoost</p><p class="tag">Streamlit</p></div>
<div class="hyp">
<div class="hcol"><p class="h"><span>P1 ·</span> Dependencia</p>
<p class="m"><b>HHI:</b> suma de las cuotas al cuadrado; mide si las compras se concentran en pocos países.</p>
<p class="m"><b>CR3 y proveedores equivalentes:</b> peso de los 3 primeros y «como si hubiera N proveedores iguales».</p>
<p class="m"><b>ABC (Pareto):</b> cuántos países explican el 80 % del valor.</p>
<p class="m"><b>Evolución de los países:</b> cambio de cuota de los 8 principales entre 2015 y 2025.</p></div>
<div class="hcol"><p class="h"><span>P2 ·</span> Previsión</p>
<p class="m"><b>Seasonal naive:</b> repite el mismo mes del año anterior; es la referencia.</p>
<p class="m"><b>Holt-Winters:</b> sigue el nivel, la tendencia y la estacionalidad.</p>
<p class="m"><b>XGBoost:</b> machine learning con árboles que aprende de los meses anteriores.</p>
<p class="m"><b>Combinación:</b> media de los tres modelos; la elegida.</p>
<p class="m"><b>Origen móvil y MASE:</b> entrenar y prever año a año, y comparar el error con la referencia.</p></div>
<div class="hcol"><p class="h"><span>P3 ·</span> Proveedores</p>
<p class="m"><b>Matriz ABC-XYZ:</b> cruza cuánto vende cada país (€) con lo estable que es (CV de los kg).</p>
<p class="m"><b>Puntuación ponderada:</b> ordena 24 candidatos por volumen, estabilidad, coste y riesgo.</p>
<p class="m"><b>Reparto con topes:</b> máximo 40 % por país y 15 % para Asia.</p>
<p class="m"><b>Valoración:</b> coste del reparto en € frente a comprar como hoy.</p></div>
</div>
</section>
"""

DIAPOSITIVAS = [
    {"titulo": "1 · Portada", "html": PORTADA,
     "notas": "Presentación del proyecto: título, pregunta de investigación y autora."},
    {"titulo": "2 · Qué son los chips", "grafico": "chips",
     "notas": "Chips = semiconductores y circuitos integrados (HS 8541 y 8542), sin la fotovoltaica ni los LED "
              "(familia 854140). El ecosistema español está liderado por empresas fabless y el 61 % no fabrica ni "
              "tiene planes de hacerlo (Mapping, p. 21). Sectores según el Mapping: automoción, máquina herramienta, "
              "aeroespacial y electrodomésticos; según la TIO 2022: telecomunicaciones, informática e ingeniería. "
              "Gráfico: en naranja la industria, que usa la electrónica como componente para fabricar; en azul los "
              "servicios, que compran equipos terminados. La automoción no es la que más compra en euros, pero fue "
              "de las más golpeadas por la crisis: por eso es el caso de negocio."},
    {"titulo": "3 · La crisis de los chips", "html": CRISIS,
     "notas": "Crisis general, de todos los sectores: coches, electrodomésticos, móviles y consolas. Causa: con la pandemia se disparó la demanda de electrónica y las fábricas, concentradas en Asia, ya iban al límite. La cifra naranja es de Datacomex: el peso de Asia en el valor de los chips importados (2022–2025 frente a 2015–2021). +200,000 M$: pérdida de ingresos de la automoción mundial en 2021 por la falta de chips; estimación citada por Naciones Unidas (DESA, World Economic Situation and Prospects, julio de 2023). +40,000: empleados de las marcas que fabrican coches en España afectados por ERTE, el 60 % de sus plantillas (Infobae, 18 sep 2021)."},
    {"titulo": "4 · Dos preguntas", "html": HIPOTESIS,
     "notas": "Hilo: problema (dependencia, P1) y solución (a quién comprar, P2). La previsión de la demanda queda "
              "como línea futura. Si preguntan por qué no hay previsión: «Mi proyecto se centra en el riesgo de "
              "dependencia y en cómo diversificar. Prever la demanda es la siguiente fase: la he empezado, y con una "
              "sola serie y sin más variables el machine learning no mejoraba a los métodos clásicos.»"},
    {"titulo": "5 · Fuentes", "html": DATOS,
     "notas": "Tres fuentes oficiales. Datacomex es la principal porque da el país de origen. Comext coincide en "
              "totales (diferencias de menos del 1 %), pero da el país de expedición. La TIO dice qué sectores usan "
              "la electrónica importada."},
    {"titulo": "6 · Así llegan los datos", "html": MUESTRA,
     "notas": "Filas reales de cada fuente, sin tocar. Datacomex: el periodo es texto ('Enero de 2015'), euros y kilos "
              "con coma decimal y el carácter provisional en un mensaje. Comext: el peso viene en cientos de kg, la "
              "columna de unidades está vacía, hay agregados como WORLD que contarían dos veces, y la fila de Alemania "
              "de diciembre de 2024 es el error de peso (30.4 millones de kg a 0.14 €/kg). INE: un Excel con forma de "
              "matriz; la fila 17 es la electrónica (CPA 26)."},
    {"titulo": "7 · Modelo de datos", "html": MODELO,
     "notas": "Esquema en estrella (Kimball): grano declarado (mes × país × código), la tabla de hechos guarda claves, medidas "
              "y columnas booleanas (True/False); las dimensiones guardan los atributos una sola vez (desnormalizadas). Clave de los hechos = fecha + "
              "id_pais + codigo. Integridad (celda 50 de 2_modelo_datos): 0 claves duplicadas, 0 fechas, países o códigos fuera "
              "de su dimensión, mismo valor total que en bruto, ninguna fila borrada. Además hay dos tablas de hechos de Comext "
              "(expedición de España y de la UE) con sus propias dimensiones: el modelo completo es una constelación de hechos. "
              "Filas: dim_fecha 140 meses, dim_pais_origen 200 países, dim_producto 19 códigos, hechos_origen 56,947."},
    {"titulo": "8 · Datos limpios y columnas calculadas", "html": DATOS_LIMPIOS,
     "notas": "Arriba, las mismas filas de la diapositiva 6, ya limpias y unidas a sus dimensiones con merge; la fila de Italia "
              "tiene el peso anómalo, por eso su peso para la serie de kg queda vacío. Estandarización de formatos (no "
              "«normalización», que en bases de datos es dividir tablas; ni escalar a media 0): texto a fecha, comas a números, "
              "cientos de kg a kg en Comext. Columnas calculadas: bloque (tarea 9, también la columna familia que agrupa los códigos "
              "de 2022 con su código antiguo), region y ue (tarea 7, UE27 actual en todo el periodo, Reino Unido como tercer país "
              "también antes del Brexit; Asia = códigos 600–799 salvo Chipre), tipo_socio (tarea 6), dato_provisional (tarea 8), "
              "peso_anomalo y peso_kg_serie (tarea 10), peso_0, valor_0, eur_kg y eur_kg_valido (tarea 11)."},
    {"titulo": "9 · Exploración (EDA) · separar los chips", "html": SEPARACION,
     "notas": "Por el código de producto. Dentro de la partida 8541 está la familia 854140 (dispositivos fotosensibles: células y paneles fotovoltaicos y LED). Con la revisión del Sistema Armonizado de 2022 se dividió en 854141 (LED), 854142 (células), 854143 (paneles) y 854149 (otros fotosensibles), por eso la lista lleva el código antiguo y los cuatro nuevos: la separación es la misma antes y después de 2022. El resto de la 8541 y toda la 8542 (circuitos integrados) son chips. Respuesta corta: «Por el código de producto: separé la familia 854140, paneles fotovoltaicos y LED, con sus cuatro códigos nuevos de 2022, y me quedé con el resto como chips.»"},
    {"titulo": "10 · Exploración (EDA) · evolución mensual", "grafico": "eda",
     "notas": "Cada hallazgo de la exploración se convirtió en una decisión de limpieza (13 tareas en 2_modelo_datos). "
              "Limitaciones (decirlas antes de que las pregunten): el kg es aproximado (no hay piezas y los chips pesan "
              "poco); parte de lo que figura como Alemania puede ser reexpedición dentro de la UE; 2024–2026 son datos "
              "provisionales; euros corrientes sin deflactar; la empresa del caso de negocio es ficticia.\n\n"
              "**¿Qué hiciste con los pesos imposibles si no los eliminaste?**\n\n"
              "*Respuesta corta:* «No eliminé ninguna fila. Las marqué con una columna booleana (True/False), `peso_anomalo`, porque el error "
              "está en el **peso**, no en el **valor**: los euros son reales. Esas filas siguen contando en todo lo que "
              "se calcula en euros (HHI, CR3, ABC) y solo su peso se excluye de la serie de kg de la previsión "
              "(`peso_kg_serie`). No imputé el peso porque sería inventarme un dato.»\n\n"
              "*Cómo los detecté (tarea 10 de 2_modelo_datos):* se marca una fila solo si cumple **los dos criterios a "
              "la vez**: (1) **€/kg imposible**: más de 100,000 kg y un €/kg por debajo del 1 % del mediano de su código; "
              "(2) **peso fuera de su serie**: más de 100 veces el peso mediano de ese país y código. Con solo el "
              "criterio 1 serían 37 filas en Datacomex; con los dos, **11**. Las revisé una a una.\n\n"
              "*Cifras (Datacomex):* 11 filas = **4.57 % de los kg** de chips y solo el **0.072 % del valor**. Ejemplo: "
              "República Checa, mayo de 2024: 3.76 M kg por 1.03 M€. El caso más llamativo (Alemania, diciembre de "
              "2024: 30.4 M kg a 0.14 €/kg) está en Comext y **no en Datacomex**: por eso la serie de kg sale de "
              "Datacomex.\n\n"
              "*Si repreguntan «¿entonces la serie tiene huecos?»:* «No hay meses vacíos: en esos meses solo falta el "
              "peso de esa fila y el resto de envíos sí cuenta. Ese mes puede quedar algo por debajo del real; es una "
              "limitación, pero menor que meter un peso 100 veces inflado, que distorsionaría la previsión.»"},
    {"titulo": "11 · Exploración (EDA) · media o mediana", "grafico": "mediana",
     "notas": "Histograma del Paso 4 de 1_eda (Comext, solo chips), en escala logarítmica. describe() de los chips: valor medio 267,323.30 € frente a una mediana de 10,542.00 €; peso medio 6,107.55 kg frente a una mediana de 42.00 kg. Un boxplot no sirve con datos tan asimétricos: marcaría como atípicos miles de envíos grandes pero reales. Por eso el criterio de pesos anómalos usa la mediana."},
    {"titulo": "12 · Exploración (EDA) · evolución anual", "grafico": "eda_anual",
     "notas": "1_eda, celda 62 (Datacomex, años completos 2015–2025; 2026 fuera porque solo llega hasta agosto). Valor: 2020 = "
              "747.43 M€; máximo 2022 = 1,468.58 M€ (+96.49 %); 2025 = 1,319.28 M€ (+76.51 %). Peso en bruto: 2020 = 13.04 M kg; "
              "máximo 2022 = 48.25 M kg (+270.10 %); 2025 = 17.02 M kg (+30.56 %). Los kg en bruto incluyen los pesos anómalos, "
              "que se marcan en 2_modelo_datos: sin ellos, 2022 = 43.88 y 2024 = 31.63 M kg (2020 y 2025 no cambian). "
              "Euros corrientes: parte de la subida del valor puede ser precio. Por qué dos gráficos y no uno: las unidades son "
              "distintas (M€ y M kg); con dos ejes la escala se puede manipular. Alternativa: índice base 2020 = 100."},
    {"titulo": "13 · Exploración (EDA) · origen frente a expedición", "grafico": "eda_origen",
     "notas": "Comext (gris) da el país desde donde se envía; Datacomex (naranja), donde se fabricó. Alemania y Países Bajos actúan como almacenes de distribución: lo que llega de ellos se fabricó en buena parte en Asia. Por eso la dependencia se mide por país de origen, con Datacomex."},
    {"titulo": "14 · Hallazgos", "html": HALLAZGOS,
     "notas": "Las cuatro decisiones de la exploración, en el orden de las diapositivas 9–13. 94.05 %: suma de las 5 barras "
              "naranjas del peso (Comext, diapositiva 9). Salto de 2022 (Datacomex, diapositiva 12): valor 747.43 → 1,468.58 M€ "
              "(+96.49 %), kg en bruto 13.04 → 48.25 M (+270.10 %); en 2025, +76.51 % en valor y +30.56 % en kg sobre 2020; "
              "euros corrientes. 11 filas con peso anómalo en Datacomex (criterio de la diapositiva 11). Origen frente a "
              "expedición (diapositiva 13): Alemania 37.78 % → 26.67 %, China 6.79 % → 14.01 % (todo el periodo del EDA, "
              "hasta agosto de 2026; en el análisis, 2015–2025, Alemania es el 26.51 %)."},
    {"titulo": "15 · P1 · HHI y CR3", "html": P1_HHI_CR3,
     "notas": "**Para explicarlo de palabra (ya no está en la diapositiva):** el **HHI** mide si las compras se "
              "concentran en pocos países; cuanto más alto, más riesgo: si falla un proveedor grande, falta mucho "
              "suministro. El **CR3** dice cuánto pesan los 3 mayores proveedores; es la forma más fácil de explicar la "
              "concentración. **Proveedores equivalentes = 10,000 ÷ HHI = 7.75:** la misma concentración que comprar a "
              "partes iguales a unos 8 países (no son países reales, es una equivalencia).\n\n"
              "HHI: la medida estándar de concentración, la que usan la Comisión Europea y la literatura de comercio "
              "para la dependencia de importaciones. En € (exposición económica) y por país de origen. 1,290.03 = baja; "
              "10,000 ÷ 1,290 = 7.75 proveedores equivalentes. Por expedición 1,796.59 (moderada) porque Alemania y "
              "Países Bajos distribuyen. CR3: los 3 primeros suman el 55.48 %. Las guías de EE. UU. son para empresas "
              "en un mercado: aquí son una referencia."},
    {"titulo": "16 · P1 · Análisis ABC", "grafico": "p1_abc",
     "notas": "El ABC es el clásico de compras y supply chain: dónde centrar el control. A = los países que suman el "
              "primer 80 % del valor; B = hasta el 95 %; C = el resto. Pocos países lo explican casi todo, y la mitad de "
              "la clase A es asiática."},
    {"titulo": "17 · P1 · Evolución de los países", "grafico": "p1_asia",
     "notas": "Cuota de los 8 países de la clase A año a año (el mismo gráfico de 3_analisis, celda 14, con n=8). "
              "China es la que más crece (del 9.35 % al 17.37 %, +8.02 puntos); Japón (−6.32) y Estados Unidos "
              "(−6.66) son los que más pierden. Asia pasa del 30 % al 42 % del valor tras la crisis; si preguntan si es "
              "casualidad: año a año, antes de la crisis la cuota de Asia va del 28.08 % al 31.64 % y después nunca baja del 38.33 % (máximo 44.10 % en 2022): no hay ningún año que se solape (3_analisis, Paso 3). De reserva: U de Mann-Whitney, p = 2.26e-20. Por eso la propuesta de P3 pone un tope a Asia."},
    {"titulo": "18 · P2 · Objetivo", "html": P3_OBJETIVO,
     "notas": "P2 busca a quién comprar y cuánto para reducir el riesgo de ruptura. Periodo 2023–2025 porque 2022 fue el "
              "año del acopio tras la crisis. La demanda que se reparte son los kg reales de 2025 (17.02 M kg, Datacomex, "
              "sin pesos anómalos): así el resultado no depende de ninguna previsión (3_analisis, paso 6)."},
    {"titulo": "19 · P2 · Paso 1 · El cálculo ABC-XYZ", "grafico": "xyz",
     "notas": "3_analisis, Paso 4 (gráfico de la celda de la matriz). Ventana 2023–2025: tres años completos, sin 2022 (picos "
              "de acopio que disparan el CV). ABC en € (cuota del valor), XYZ con el CV de los kg mensuales (peso_kg_serie; "
              "mes sin envíos = 0 kg). Umbrales adaptados X ≤ 50 %, Y 50–100 %, Z > 100 %; los orientativos (10 % / 25 %) son "
              "para almacenes (Niekurzak y Mikulik). Resultado: 2 X, 18 Y y 126 Z. Escala logarítmica en los dos ejes porque "
              "los países C llegan a un CV del 600 %. Sensibilidad con 2024–2025: el orden del CV casi no cambia (Spearman 0.88)."},
    {"titulo": "20 · P2 · Paso 1 · Matriz ABC-XYZ", "html": P3_MATRIZ,
     "notas": "ABC por valor (€): A = primer 80 %, B = hasta el 95 %, C = resto. XYZ por estabilidad de los kg mensuales "
              "(CV): X ≤ 50 %, Y 50–100 %, Z > 100 %; los umbrales clásicos (10 % y 25 %) son para almacenes y aquí casi "
              "todo saldría Z. Candidatos A + B + CY (decisión 2.10, 15 nov). CZ: 122 países con el 3.26 % del valor."},
    {"titulo": "21 · P2 · Paso 1 · El gráfico ABC-XYZ", "grafico": "xyz_graf",
     "notas": "Gráfico de dispersión de 3_analisis, Paso 4 (en la misma celda que la matriz). Eje x: cuota del valor "
              "2023–2025; eje y: CV de los kg mensuales; los dos en escala logarítmica porque los países C llegan a un CV "
              "del 600 %. Líneas de puntos: 50 % y 100 %. A y B con nombre y color por región; C en gris. Si preguntan por China: la XYZ se calcula con los kg; en euros su CV es solo del 39.22 %, así que el valor que compramos es regular y lo irregular es el peso (pocos envíos muy pesados y baratos)."},
    {"titulo": "22 · P2 · Paso 2 · Puntuación", "html": P3_PUNTUACION,
     "notas": "Evaluación de proveedores con varios criterios, no solo el precio (Weber et al., 1991; Ho et al., 2010). "
              "Percentiles dentro de los candidatos para que los cuatro criterios tengan la misma escala. Pesos iguales "
              "(decisión del 16 nov, revisable)."},
    {"titulo": "23 · P2 · Paso 3 · Reparto", "grafico": "p3",
     "notas": "Reparto proporcional a la puntuación con tres límites: 40 % por país, Asia ≤ 15 % y capacidad (kg medios "
              "al año que ya envió en 2023–2025). «Hoy» = los mismos kg con las cuotas reales. Valoración: kg × €/kg mediano."},
    {"titulo": "24 · P2 · El dilema y la respuesta", "grafico": "dilema",
     "notas": "Reducir Asia concentra en Alemania porque las alternativas no asiáticas son pequeñas. Asia ≤ 15 % es el "
              "compromiso (3_analisis, paso 6, demanda real de 2025): Asia 21.18 % → 15.00 %, Alemania 33.05 %, HHI en kg "
              "2,571.46 → 1,819.47 (justo por encima del umbral de 1,800 de concentración alta; los umbrales son una referencia), "
              "coste +7.69 %. Asia ≤ 20 % dejaría el HHI moderado (1,615.76) pero Asia casi no baja (20.00 %). Con Asia ≤ 5 % "
              "solo se cubre el 96.95 % de la demanda: falta capacidad fuera de Asia. China baja de 2.29 a 1.31 M kg. Cautela: el origen «Alemania» puede incluir chips asiáticos reexpedidos. H3 se confirma con matices."},
    {"titulo": "A1 · Qué predecimos y cómo", "html": P2_MASE,
     "notas": "El MASE divide el error medio absoluto del modelo entre el error medio absoluto del seasonal naive dentro "
              "del entrenamiento (repetir el mismo mes del año anterior). Ventaja: no tiene unidades y se puede comparar. "
              "A 12 meses ningún modelo baja de 1 por el cambio de nivel (acopio de 2022–2024 y bajada de 2025): lo "
              "importante es la comparación entre modelos. Origen móvil = validación como en la vida real, sin usar el futuro."},
    {"titulo": "A2 · Los datos con los que contamos", "grafico": "p2_datos",
     "notas": "No me limité a meter datos en un modelo: primero observé la serie. 140 meses (2015 – agosto 2026), sin "
              "los pesos anómalos. Entrenamiento 2015–2025 (132 meses) y comprobación con enero–agosto de 2026 (8 meses), "
              "que los modelos no han visto. Tres etapas: estable (2015–2021), pico (2022–2024, tensiones en la cadena de "
              "suministro y acopio) y enfriamiento (2025). Un cambio de nivel así hace que predecir sea exigente, y explica "
              "por qué ningún MASE baja de 1."},
    {"titulo": "A3 · Modelos individuales", "html": P2_MODELOS,
     "notas": "MASE: error medio absoluto del modelo dividido por el del seasonal naive dentro del entrenamiento. "
              "Ningún modelo baja de 1 a 12 meses por el cambio de nivel (acopio de 2022–2024 y bajada de 2025). "
              "Origen móvil: 9 previsiones simuladas a 12 meses, de diciembre de 2022 a diciembre de 2024. "
              "Holt-Winters: se probaron 4 variantes; la elegida es log + tendencia amortiguada (la tendencia se frena "
              "y no se proyecta sin fin)."},
    {"titulo": "A4 · La combinación", "html": P2_MODELOS_B,
     "notas": "XGBoost usa como variables los kg de meses anteriores, la media de los 3 meses anteriores y el mes del "
              "año; prevé de forma recursiva (cada previsión pasa a ser historia del mes siguiente). Probé variables "
              "externas (IPRIM, ventas y producción de coches): la producción mejora a XGBoost solo, pero no a la "
              "combinación. H2 (XGBoost mejora a los clásicos) no se confirma; combinar es lo más preciso, como en la "
              "competición M4."},
    {"titulo": "A5 · Sí, con límites: 2026", "grafico": "p2",
     "notas": "La combinación prevé 16.07 M kg para 2026 (2025: 17.02 M kg). En enero–agosto se queda un 14.25 % corta: "
              "por eso la recomendación es stock de seguridad y revisión mensual. Los datos de 2026 son provisionales."},
]


# ---------------------------------------------------------------------------
# Guion de la presentación (20 minutos): tiempo y lo que se dice en cada diapositiva.
# Las notas de cada diapositiva quedan debajo, como apoyo para las preguntas.
# ---------------------------------------------------------------------------
GUION = {
    1: ("0:20", "1 · El problema",
        "Buenos días. Me llamo Jessica y llevo 18 años trabajando en cadena de suministro. Si algo he aprendido es "
        "que **cuando falla un proveedor, se para la cadena**. Mi proyecto analiza si España tiene riesgo de "
        "dependencia de proveedores en las importaciones de chips y si hay alternativas para diversificar."),
    2: ("0:35", "1 · El problema",
        "Primero, qué son los chips: el componente que procesa y guarda la información en casi cualquier aparato, "
        "del móvil al coche. **6 de cada 10 empresas del sector en España no los fabrican**: dependemos de "
        "importarlos. A la derecha, los sectores que más usan la electrónica importada."),
    3: ("1:05", "1 · El problema",
        "¿Y qué pasa cuando esos chips no llegan? Lo vimos con la **crisis de los chips de 2020 a 2022**. Con la "
        "pandemia se disparó la demanda de ordenadores, móviles y consolas para teletrabajar y estudiar desde casa. "
        "Las fábricas, concentradas en muy pocos países de Asia, ya trabajaban al límite. Resultado: **escasez en "
        "todos los sectores**, de los coches a las lavadoras y las consolas. Solo la automoción perdió más de "
        "200,000 millones de dólares en 2021, y en España más de 40,000 trabajadores de las fábricas de coches "
        "estaban en ERTE. Y no es historia: este noviembre vuelve "
        "a hablarse de crisis. Además, hoy **el 42 % de lo que importamos viene de Asia**, cuando antes era el 30 %.\n\n"
        "Y duele más a quien trabaja **just in time**, con poco stock, como la automoción: en 2021 se fabricaron 724,000 vehículos menos que en 2019. **Conocer a tus proveedores** es lo que permite reaccionar."),
    4: ("0:25", "1 · El problema",
        "Justo eso es lo que estudia este proyecto, con dos preguntas. **P1**, ¿de quién dependemos y cuánto? "
        "Y **P2**, ¿hay proveedores alternativos y fiables?"),
    5: ("0:30", "2 · Los datos",
        "Para responder fui a los datos oficiales. Tres fuentes: **Datacomex**, la principal, porque da el país "
        "donde se fabrica el chip; **Comext**, de Eurostat, que da el país desde donde se envía; y la **tabla "
        "input-output del INE**, que dice qué sectores usan la electrónica. Los datos de comercio son mensuales, de enero "
        "de 2015 a agosto de 2026: todo lo disponible."),
    6: ("0:30", "2 · Los datos",
        "Así llegan, tal cual: fechas en texto, comas decimales, pesos en otra unidad, agregados que contarían dos "
        "veces y algún peso imposible. No se pueden usar directamente."),
    7: ("0:30", "2 · Los datos",
        "Antes de analizar, organicé los datos con pandas en un **modelo en estrella**: una tabla de hechos con las importaciones de cada "
        "mes, país y código, y tres dimensiones con los atributos de fecha, país y producto. Las tablas se unen por sus "
        "claves y comprobé que no hay ninguna clave duplicada ni perdida. Es el formato estándar para análisis y cuadros de mando."),
    8: ("0:30", "2 · Los datos",
        "Así quedan los datos: las mismas filas que vimos en bruto, ya limpias. Estandaricé los formatos: el texto pasa a "
        "fecha y las comas a números. Y añadí columnas calculadas a partir de los códigos: el **bloque** (chips o fotovoltaica), "
        "la **región** (UE, Asia o resto), que es la que uso para medir el peso de Asia, y las columnas booleanas, como el peso anómalo, que veremos cómo detecto en la exploración."),
    9: ("0:45", "2 · Los datos",
        "Con los datos ordenados, empieza la exploración. Descargué los 19 códigos que el comercio exterior clasifica como semiconductores, las partidas 8541 y 8542. "
        "Al mirar cuánto pesaba cada uno, apareció una sorpresa: **la mayor parte no eran chips**. Dentro de la 8541 "
        "hay una familia, la 854140, que son **paneles solares y LED**: las cinco barras naranjas suman el "
        "**94.05 % de los kg** *(señalarlas)*. Si no los separaba, al medir en kg estaría midiendo paneles solares. Así que "
        "la separé **por su código**, incluidos los 4 códigos nuevos de 2022, y me quedé con los **14 códigos de "
        "chips**, sobre todo procesadores y circuitos integrados *(señalar el bloque azul)*. A partir de aquí, todo es "
        "solo de chips."),
    10: ("0:40", "2 · Los datos",
        "Con los chips ya separados, miré cómo evolucionan. **En 2022 el valor da un salto** y se mantiene. En el peso "
        "aparece un **pico imposible** en diciembre de 2024: Alemania, 30.44 millones de kg a 0.14 €/kg. Ahora veremos "
        "cómo lo detecto. Y la fotovoltaica va por su cuenta: sigue el boom del autoconsumo solar. "
        "Por eso se analizan por separado."),
    11: ("0:45", "2 · Los datos",
        "¿Cómo detecto un peso imposible sin mirar las filas una a una? Primero miré cómo son los envíos. Son muy desiguales: hay envíos de pocos euros y otros de "
        "millones. El valor medio es de 267,323.30 €, pero la mediana es de 10,542.00 €: unos pocos envíos enormes "
        "tiran de la media. Por eso uso **la mediana** como referencia de lo normal. Y con ella defino el criterio de "
        "los pesos anómalos: una función marca la fila si el precio por kilo es menos del 1 % de la mediana de su "
        "código y además pesa más de 100 veces la mediana de su país. Las filas no se borran."),
    12: ("0:40", "2 · Los datos",
        "Volvamos al salto de 2022, ahora año a año, en valor y en kg. Partiendo de 2020, el año de la pandemia: en 2022 "
        "el valor **casi se duplica** y los kg **casi se cuadruplican**. Es el acopio: se compra todo lo que se puede. "
        "En 2025 los kg casi vuelven al nivel de 2020, pero el valor sigue **un 76.51 % por encima**: cada kg cuesta más."),
    13: ("0:40", "2 · Los datos",
        "Y lo más importante: **¿de dónde vienen los chips?** Comext dice desde dónde se envían; Datacomex, dónde se "
        "fabricaron. Alemania baja del 37.78 % al 26.67 % y China pasa del 6.79 % al 14.01 %. **Alemania envía, pero Asia fabrica.** "
        "Por eso mido la dependencia por país de origen."),
    14: ("0:30", "2 · Los datos",
        "Resumo la exploración en cuatro decisiones. Los paneles solares se separan: **el estudio es solo de chips**. "
        "El salto de 2022 obliga a **comparar antes y después de la crisis**, y en proveedores uso 2023–2025, sin el acopio. "
        "Los pesos imposibles se detectan con la mediana y se marcan, sin borrar nada. Y como Alemania envía pero Asia "
        "fabrica, **mido por país de origen**.\n\n"
        "*Puente:* «Con los datos limpios, la primera pregunta: ¿de quién dependemos?»"),
    15: ("1:00", "3 · P1 Dependencia",
         "Para medir la concentración uso el **HHI**, el índice estándar: suma los cuadrados de las cuotas. Sale "
         "**1,290.03: concentración baja**, equivalente a comprar a 7.75 proveedores iguales. El **CR3** dice que los "
         "tres primeros países suman el 55.48 %. Si miramos el país que envía, sube a 1,796.59, porque Alemania y Países "
         "Bajos actúan como distribuidores."),
    16: ("0:50", "3 · P1 Dependencia",
         "El **análisis ABC**, el clásico de compras, dice dónde centrar el control: **8 países explican el 80.70 % del "
         "valor**, y la mitad son asiáticos. Dependemos de pocos países, aunque ninguno domina."),
    17: ("1:10", "3 · P1 Dependencia",
         "Y aquí está la clave: cómo evolucionan esos 8 países. **China es la que más crece**, del 9.35 % al 17.37 %, "
         "mientras Japón y Estados Unidos pierden peso. Asia pasa del 30 % al 42 % del valor.\n\n"
         "**Respuesta a P1:** no dependemos de un país, sino de **una región que gana peso**. H1 se confirma en parte.\n\n"
         "*Puente:* «Ya sabemos de quién dependemos. La segunda pregunta: ¿hay alternativas fiables?»"),
    18: ("0:30", "4 · P2 Proveedores",
         "El objetivo es repartir lo que España importó en 2025, **17.02 millones de kg**, entre proveedores fiables para **reducir el riesgo de "
         "ruptura**. Uso 2023–2025, después del acopio de 2022, y lo hago en tres pasos."),
    19: ("0:50", "4 · P2 Proveedores",
         "No basta con saber a quién compramos más: también hay que saber **si nos envía de forma regular**. En esta "
         "tabla están los 146 países de 2023–2025. Primero, su cuota del valor, ordenada de mayor a menor: con la "
         "acumulada salen las clases **A, B y C**. Después, los kg que llegan cada mes: con el **coeficiente de "
         "variación**, la desviación típica entre la media, mido cuánto se alejan los meses de su media. Hasta el 50 % "
         "es **X**, estable; hasta el 100 %, **Y**; por encima, **Z**, irregular."),
    20: ("0:50", "4 · P2 Proveedores",
         "**Paso 1, la matriz ABC-XYZ**: juntando las dos letras de la tabla, cruzo el valor con la estabilidad de los envíos. Me quedo con los países "
         "importantes y estables: **24 candidatos de 146**. Los irregulares quedan fuera."),
    21: ("0:30", "4 · P2 Proveedores",
         "En el gráfico, cada punto es un país de la tabla: a la derecha, más importante; arriba, más irregular. "
         "**Taiwán** está abajo, es el más estable; **China** está arriba, por unos pocos envíos muy pesados. "
         "Así se ve por qué China es un proveedor crítico: muy importante, pero muy irregular."),
    22: ("0:40", "4 · P2 Proveedores",
         "**Paso 2, la puntuación**: cada candidato se valora por **volumen, estabilidad, coste y riesgo**, con el "
         "mismo peso. Es la evaluación de proveedores con varios criterios, no solo el precio."),
    23: ("0:40", "4 · P2 Proveedores",
         "**Paso 3, el reparto**: cada país recibe kg según su puntuación, con tres reglas: **ningún país por "
         "encima del 40 %, Asia como máximo el 15 %** y sin pasar de lo que ya es capaz de enviar."),
    24: ("0:50", "4 · P2 Proveedores",
         "Y aparece el dilema: si reduzco más Asia, **concentro en Alemania**, porque las alternativas son pequeñas. "
         "El 15 % es el compromiso: Asia baja del 21.18 % al 15 % de los kg, aunque Alemania sube al 33.05 % y la "
         "concentración queda justo en el límite de alta. Si bajo más Asia, ni siquiera cubro toda la demanda. "
         "El precio: **un 7.69 % más de coste**, que hay que entender como un seguro.\n\n"
         "**Respuesta a P2:** sí hay alternativas, pero son pequeñas. H3 se confirma con matices.\n\n"
         "*Puente:* «Con esto respondo las dos preguntas. Vamos a las conclusiones.»"),
    25: ("0:50", "Anexo · Previsión (línea futura)",
         "Predecimos los **kg de chips al mes** de España. Para comparar modelos uso el **MASE**: el error del "
         "modelo dividido por el de un método ingenuo, repetir el dato del mismo mes del año anterior. Por debajo "
         "de 1, el modelo mejora al ingenuo. Y lo valido con origen móvil: como en la vida real, sin mirar el futuro."),
    26: ("0:40", "Anexo · Previsión (línea futura)",
         "Antes de modelar, miré la serie: 140 meses. Entreno con 2015–2025 y compruebo con 2026, que los modelos "
         "no han visto. Hay **tres etapas muy distintas**: estable, un pico en 2022–2024 y una bajada en 2025. "
         "**Por eso predecir es exigente.**"),
    27: ("0:50", "Anexo · Previsión (línea futura)",
         "Probé tres enfoques. El **seasonal naive**, la referencia: repite el año anterior. **Holt-Winters**, el "
         "clásico de series temporales, con tendencia amortiguada. Y **XGBoost**, machine learning con árboles de "
         "decisión. El mejor de los tres es Holt-Winters, con un MASE de 1.39."),
    28: ("0:40", "Anexo · Previsión (línea futura)",
         "La mejor opción es **combinarlos**: la media de los tres compensa sus errores y baja a **1.32**. ¿Mejora "
         "el machine learning a los clásicos? **No**: XGBoost, con 1.47, no supera a Holt-Winters. H2 no se "
         "confirma."),
    29: ("1:00", "Anexo · Previsión (línea futura)",
         "La combinación prevé **16.07 millones de kg para 2026**, frente a los 17.02 de 2025. En lo que llevamos de "
         "año es el modelo más preciso, pero **se queda corta**, un 14.25 %.\n\n"
         "**Respuesta a P2:** sí, con límites. Por eso recomiendo **stock de seguridad y revisarla cada mes**.\n\n"
         "*Puente:* «Y con esto, gracias.»"),
}

# ---------------------------------------------------------------------------
# Diapositiva con gráfico: quién usa la electrónica importada (TIO 2022)
# ---------------------------------------------------------------------------
def figura_tio(alto):
    """Gráfico de los 15 sectores que más usan la electrónica importada (INE, TIO 2022)."""
    tio = leer("tio_cpa26").copy()
    tio["cuota_%"] = tio["importado_m_eur"] / tio["importado_m_eur"].sum() * 100
    tio["puesto"] = tio["importado_m_eur"].rank(ascending=False, method="min").astype(int)
    # Industria manufacturera (NACE 10-33): la usa como componente; el resto, como equipo terminado
    nace_inicio = tio["nace"].str.extract(r"^(\d+)")[0].astype(float)
    tio["tipo"] = np.where(nace_inicio.between(10, 33), "Industria: lo usa para fabricar",
                           "Servicios: compra equipos terminados")
    # Nombres cortos de los sectores (el nombre completo del INE sale al pasar el ratón)
    cortos = {"Servicios de telecomunicaciones": "Telecomunicaciones",
              "Servicios de programación": "Informática y programación",
              "Servicios técnicos de arquitectura": "Arquitectura e ingeniería",
              "Servicios deportivos": "Ocio y deporte",
              "Productos informáticos": "Fabricación de electrónica",
              "Construcciones": "Construcción",
              "Servicios de reparación e instalación": "Reparación de maquinaria",
              "Servicios de publicidad": "Publicidad y estudios de mercado",
              "Servicios de seguridad": "Seguridad y servicios a empresas",
              "Equipo eléctrico": "Equipo eléctrico",
              "Servicios de atención sanitaria": "Sanidad",
              "Servicios de reparación de ordenadores": "Reparación de ordenadores",
              "Vehículos de motor": "Automoción",
              "Servicios de creación": "Cultura y espectáculos",
              "Maquinaria y equipo": "Maquinaria"}
    corto = lambda n: next((v for k, v in cortos.items() if n.startswith(k)), n[:30])
    tio["sector"] = tio["rama_nombre"].map(corto)
    mostrar = tio[tio["puesto"] <= 15].sort_values("importado_m_eur")
    fig = px.bar(mostrar, x="importado_m_eur", y="sector", orientation="h", color="tipo", hover_name="rama_nombre",
                 text=mostrar["cuota_%"].map("{:.1f} %".format),
                 color_discrete_map={"Industria: lo usa para fabricar": NARANJA,
                                     "Servicios: compra equipos terminados": AZUL_MEDIO},
                 hover_data={"cuota_%": ":.2f", "puesto": True, "tipo": False, "sector": False},
                 labels={"importado_m_eur": "Millones de € importados", "sector": "", "tipo": "",
                         "cuota_%": "% del total", "puesto": "Puesto"})
    fig.update_traces(textposition="outside", textfont_size=12, cliponaxis=False)
    fig.update_xaxes(range=[0, mostrar["importado_m_eur"].max() * 1.18])
    fig.update_yaxes(tickfont_size=13, categoryorder="total ascending")
    fig.update_layout(height=max(alto - 150, 420) + 45, margin=dict(t=6, b=10, l=10, r=10),
                      legend=dict(orientation="h", yanchor="top", y=-0.13, x=0, xanchor="left", font_size=12))   # empieza donde empiezan las barras  # LETRA DE LA LEYENDA: font_size
    return fig


# Guiones suaves (&shy;) para que las palabras largas se partan bien en las tarjetas
CORTES = {"Telecomunicaciones": "Telecomuni&shy;caciones", "Electrodomésticos": "Electrodo&shy;mésticos",
          "Máquina herramienta": "Máquina herra&shy;mienta"}


def diapositiva_chips(alto):
    """Diapositiva 2: qué son los chips, en qué productos y sectores están y quién usa la electrónica importada."""
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Contexto</p>"
        "<h2 style='margin:0.2rem 0 0.6rem; padding:0'>Qué son los chips y en qué sectores se usan</h2>",
        unsafe_allow_html=True)
    izq, der = st.columns([2, 3], gap="large")
    tarjetas = "".join(
        f"<div style='background:#E9E6DD; border-radius:8px; padding:10px 12px; display:flex; flex-direction:column; "
        f"align-items:center; justify-content:center; gap:8px; min-width:0; text-align:center'>"
        f"<span style='font-size:3.6rem; line-height:1'>{icono}</span>"   # TAMAÑO DEL DIBUJO: cambia 3.6rem
        f"<span style='min-width:0; font-size:0.95rem'><b style='color:#14213D'>{CORTES.get(sector, sector)}</b></span></div>"
        for _, icono, nombre, sector in PRODUCTOS)
    alto_bloque = max(alto - 150, 420) + 45     # mismo alto que el gráfico (con su título)
    titulo_col = ("<p style='margin:0 0 0.5rem; height:1.6rem; color:#3D4A63; font-size:1.05rem; white-space:nowrap'>{}</p>")
    izq.markdown(titulo_col.format("Procesan y guardan la información de casi cualquier aparato."),
                 unsafe_allow_html=True)
    der.markdown(titulo_col.replace("white-space:nowrap", "white-space:nowrap; text-align:center").format(
        "¿Quién usa la electrónica importada en España?"), unsafe_allow_html=True)
    izq.markdown(
        f"<div style='height:{alto_bloque}px; display:flex; flex-direction:column; gap:12px; margin-top:0'>"
        f"<div style='flex:1; display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); grid-auto-rows:1fr; "
        f"gap:12px'>{tarjetas}</div>"
        "<div style='background:#14213D; color:#F2994A; border-radius:8px; padding:16px 18px; "
        "font-weight:700; line-height:1.3'>6 de cada 10 empresas del sector de los chips en España no los fabrican "
        "ni prevén hacerlo: dependemos de importarlos.</div></div>", unsafe_allow_html=True)
    der.plotly_chart(figura_tio(alto), width="stretch", config={"displayModeBar": False})
    st.caption("Fuentes: AMETIC e ICEX (2023), Mapping of the Spanish Microelectronics Ecosystem; INE, Tablas "
               "Input-Output 2022 (los 15 sectores que más usan; CPA 26 incluye ordenadores y móviles, no solo chips).")


P1_FILAS = [
    ("HHI", "Suma de las cuotas (%) de cada país al cuadrado, de 0 a 10,000.<br>Baja &lt; 1,500 · moderada 1,500–1,800 · alta 1,800–2,500 · muy alta &gt; 2,500.",
     "Origen: <b>1,290.03 (baja)</b><br>Expedición: 1,796.59 (moderada)"),
    ("CR3", "Cuota de los 3 primeros países.", "<b>55.48 %</b>: Alemania, Países Bajos y China"),
    ("Proveedores equivalentes", "10,000 ÷ HHI: como si comprara a N países del mismo tamaño.", "<b>7.75</b> por origen<br>5.57 por expedición"),
    ("ABC (Pareto)", "Cuántos países explican el 80 % del valor.", "<b>8 de 188 países</b> (80.70 %)<br>cuatro son asiáticos"),
]


def _cabecera_p1(parte):
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        f"color:#B4530F; margin:0'>Resolvemos las preguntas · {parte}</p>"
        "<h2 style='margin:0.2rem 0 0.8rem; padding:0'><span style='color:#F2994A'>P1 ·</span> "
        "¿De quién dependemos y cuánto?</h2>", unsafe_allow_html=True)


def diapositiva_p1(alto):
    """P1 (1 de 2): concentración. Tabla de métodos y HHI por año."""
    import pandas as pd
    _cabecera_p1("1 de 2 · Concentración")
    izq, der = st.columns([1, 1], gap="large")
    td = "padding:10px 10px; border-bottom:1px solid #D8D3C7; vertical-align:top; line-height:1.35"
    th = "background:#14213D; color:#F7F6F2; text-align:left; padding:9px 10px"
    filas = "".join(
        f"<tr><td style='{td}; font-weight:700; color:#14213D'>{m}</td><td style='{td}; color:#3D4A63'>{e}</td>"
        f"<td style='{td}; color:#14213D'>{r.replace('<b>', '<b style=&quot;color:#B4530F&quot;>')}</td></tr>"
        for m, e, r in P1_FILAS)
    izq.markdown(f"<table style='border-collapse:collapse; width:100%; font-size:0.95rem'>"
                 f"<tr><th style='{th}'>Método</th><th style='{th}'>Qué es</th><th style='{th}'>Resultado (2015–2025)</th></tr>"
                 f"{filas}</table>", unsafe_allow_html=True)

    o, e = origen_chips(), expedicion_chips()

    def hhi_anual(d):
        cuotas = d.groupby(["anio", "pais"])["valor_eur"].sum()
        cuotas = cuotas / cuotas.groupby("anio").transform("sum") * 100
        return (cuotas ** 2).groupby("anio").sum()

    hhi = pd.DataFrame({"Por origen": hhi_anual(o), "Por expedición": hhi_anual(e)}).reset_index()
    hhi = hhi.melt(id_vars="anio", var_name="Fuente", value_name="HHI")
    fig = px.line(hhi, x="anio", y="HHI", color="Fuente", markers=True, title="HHI por año",
                  color_discrete_map={"Por origen": NARANJA_OSCURO, "Por expedición": GRIS_AZUL}, labels={"anio": ""})
    for umbral, texto in [(1500, "moderada"), (1800, "alta")]:
        fig.add_hline(y=umbral, line_dash="dot", line_color="grey", annotation_text=texto,
                      annotation_position="top left", annotation_font_size=11)
    fig.update_xaxes(dtick=1)
    fig.update_layout(height=max(alto - 170, 380), margin=dict(t=50, b=10, l=10, r=10), legend_title_text="",
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, x=1, xanchor="right", font_size=13))
    der.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Fuentes: Datacomex (país de origen) y Eurostat Comext (país de expedición), valor en €, 2015–2025. "
               "Escala del HHI: guías de concentración de EE. UU. (2010 y 2023).")


def diapositiva_p1_asia(alto):
    """P1: evolución de la cuota de los 8 países de la clase A y el cambio 2015 → 2025."""
    import pandas as pd
    from plotly.subplots import make_subplots
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Resolvemos las preguntas</p>"
        "<h2 style='margin:0.2rem 0 0.4rem; padding:0'><span style='color:#F2994A'>P1 ·</span> "
        "¿De quién dependemos y cuánto?</h2>", unsafe_allow_html=True)
    o = origen_chips()
    cuota = o.groupby(["anio", "pais"])["valor_eur"].sum()
    cuota = (cuota / cuota.groupby("anio").transform("sum") * 100).unstack(fill_value=0)
    top = o.groupby("pais")["valor_eur"].sum().nlargest(8).index          # los 8 países de la clase A (3_analisis, celda 14)
    region = o.drop_duplicates("pais").set_index("pais")["region"]
    anios = cuota.index.values

    # Cálculos: cuota en 2015 y 2025 y cambio en puntos porcentuales
    calc = pd.DataFrame({"c2015": cuota.loc[anios.min(), top], "c2025": cuota.loc[anios.max(), top]})
    calc["cambio"] = calc["c2025"] - calc["c2015"]

    izq, der = st.columns([3, 2], gap="large")
    src = imagen("analisis/cuota_paises")          # gráfico de 3_analisis, Paso 1 (celda 14)
    with izq.container(border=True):
        st.markdown(
            "<div style='display:flex; justify-content:space-between; align-items:baseline; gap:8px; margin-bottom:6px'>"
            "<span style='font-weight:700; color:#14213D; font-size:1.1rem'>Cuota de los 8 países de la clase A por año "
            "(gráfico de líneas)</span><span style='font-size:0.8rem; color:#5B6478; white-space:nowrap'>"
            "<span style='background:#14213D; color:#F7F6F2; font-weight:700; border-radius:5px; padding:2px 8px; "
            "margin-right:6px'>Fuente: Datacomex</span>📓 3_analisis · Paso 1</span></div>"
            + (f"<div style='text-align:center; background:#FFFFFF; border-radius:6px'><img src='{src}' "
               f"style='max-width:100%; max-height:{max(alto - 120, 380)}px'></div>" if src else "Falta la imagen"),
            unsafe_allow_html=True)

    def flecha(v):
        return f"<span style='color:{'#B4530F' if v > 0 else '#3D5A80'}; font-weight:700'>{'▲' if v > 0 else '▼'} {v:+.2f}</span>"

    td = "padding:6px 8px; border-bottom:1px solid #D8D3C7; text-align:right"
    th = "background:#14213D; color:#F7F6F2; padding:7px 8px; text-align:right; font-weight:600"
    filas = "".join(
        f"<tr><td style='{td}; text-align:left; font-weight:600; color:{'#B4530F' if region.get(p) == 'Asia' else '#14213D'}'>{p}</td>"
        f"<td style='{td}'>{r.c2015:.2f} %</td><td style='{td}'>{r.c2025:.2f} %</td>"
        f"<td style='{td}'>{flecha(r.cambio)}</td></tr>"
        for p, r in calc.iterrows())
    der.markdown(
        "<p style='font-weight:700; color:#14213D; margin:0.3rem 0 0.4rem'>Cálculos: cuota del valor importado</p>"
        f"<table style='border-collapse:collapse; width:100%; font-size:0.9rem'><tr>"
        f"<th style='{th}; text-align:left'>País</th><th style='{th}'>2015</th><th style='{th}'>2025</th>"
        f"<th style='{th}'>Cambio (puntos)</th></tr>{filas}</table>"
        "<p style='font-size:0.8rem; color:#5B6478; margin:0.4rem 0 0.8rem'>Cambio = cuota de 2025 menos cuota de 2015, "
        "en puntos porcentuales. En naranja, los países asiáticos.</p>"
        "<div style='background:#14213D; color:#F7F6F2; border-radius:8px; padding:12px 16px; line-height:1.4'>"
        "<b style='color:#F2994A'>Respuesta a P1:</b> dependemos de pocos países (8 explican el 80.70 %), pero "
        "ninguno domina. <b style='color:#F2994A'>China es la que más crece</b>; Japón y Estados Unidos pierden peso.</div>",
        unsafe_allow_html=True)
    st.caption("Fuente: Datacomex, país de origen, valor en € de los chips, 2015–2025. ")


def diapositiva_p1_abc(alto):
    """P1: análisis ABC (Pareto) en detalle, con el gráfico de los países ordenados por valor."""
    import pandas as pd
    import plotly.graph_objects as go
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Resolvemos las preguntas</p>"
        "<h2 style='margin:0.2rem 0 0.6rem; padding:0'><span style='color:#F2994A'>P1 ·</span> "
        "¿De quién dependemos y cuánto?</h2>", unsafe_allow_html=True)
    o = origen_chips()
    abc = o.groupby(["pais", "region"])["valor_eur"].sum().reset_index().sort_values("valor_eur", ascending=False)
    abc["cuota"] = abc["valor_eur"] / abc["valor_eur"].sum() * 100
    abc["acumulada"] = abc["cuota"].cumsum()
    anterior = abc["acumulada"] - abc["cuota"]
    abc["clase"] = np.select([anterior < 80, anterior < 95], ["A", "B"], default="C")
    res = abc.groupby("clase").agg(paises=("pais", "size"), cuota=("cuota", "sum"))
    clase_a = abc[abc["clase"] == "A"]
    asiaticos = int((clase_a["region"] == "Asia").sum())

    celda = "padding:10px 14px; vertical-align:top; line-height:1.4; color:#2A3550"
    cab = "background:#14213D; color:#F7F6F2; text-align:left; padding:9px 14px; font-weight:600"
    st.markdown(
        "<table style='border-collapse:collapse; width:100%; font-size:0.98rem'>"
        f"<tr><th style='{cab}; width:24%'>Método</th><th style='{cab}; width:38%'>¿Para qué sirve?</th>"
        f"<th style='{cab}'>¿Cómo se calcula?</th></tr>"
        f"<tr><td style='{celda}; font-size:1.5rem; font-weight:700; color:#14213D'>Análisis ABC (Pareto)</td>"
        f"<td style='{celda}'>Encontrar los pocos países que concentran casi todo el valor: donde hay que vigilar "
        "el riesgo y negociar.</td>"
        f"<td style='{celda}'>Se ordenan los países por valor importado y se suma la cuota acumulada: "
        "<b>A</b> hasta el 80 % · <b>B</b> hasta el 95 % · <b>C</b> el resto.</td></tr></table>",
        unsafe_allow_html=True)

    izq, der = st.columns([2, 3], gap="large")
    tarjetas = "".join(
        f"<div style='flex:1; background:{fondo}; color:{texto}; border-radius:8px; padding:10px 12px'>"
        f"<div style='font-weight:700; font-size:1.05rem'>Clase {c}</div>"
        f"<div style='font-size:1.6rem; font-weight:700; line-height:1.1'>{res.loc[c, 'paises']} países</div>"
        f"<div style='font-size:0.9rem'>{res.loc[c, 'cuota']:.2f} % del valor</div></div>"
        for c, fondo, texto in [("A", "#F2994A", "#14213D"), ("B", "#F6C79D", "#14213D"), ("C", "#E9E6DD", "#14213D")])
    izq.markdown(
        "<p style='font-weight:700; color:#14213D; margin:0.8rem 0 0.4rem'>Resultado</p>"
        f"<div style='display:flex; gap:10px'>{tarjetas}</div>"
        "<p style='font-weight:700; color:#14213D; margin:1rem 0 0.3rem'>Interpretación</p>"
        f"<p style='color:#2A3550; line-height:1.45; margin:0'>Solo <b>{len(clase_a)} de {len(abc)} países</b> explican "
        f"el {res.loc['A', 'cuota']:.2f} % del valor: {', '.join(clase_a['pais'])}. "
        f"<b style='color:#B4530F'>{asiaticos} de los {len(clase_a)} son asiáticos.</b> Dependemos de pocos países, "
        "aunque ninguno domina.</p>", unsafe_allow_html=True)

    top = abc.head(20)
    colores = top["clase"].map({"A": NARANJA, "B": "#F6C79D", "C": "#C9C3B5"})
    fig = go.Figure()
    fig.add_bar(x=top["pais"], y=top["cuota"], marker_color=colores, name="Cuota (%)")
    fig.add_scatter(x=top["pais"], y=top["acumulada"], yaxis="y2", mode="lines+markers", name="Acumulada (%)",
                    line=dict(color="#14213D"))
    fig.add_hline(y=80, yref="y2", line_dash="dot", line_color="grey")
    fig.update_layout(height=max(alto - 260, 320), margin=dict(t=40, b=10, l=10, r=10),
                      title="Los 20 primeros países por valor importado (2015–2025)",
                      yaxis=dict(title="% del valor"), yaxis2=dict(overlaying="y", side="right", range=[0, 105],
                                                                   title="% acumulado"),
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, x=1, xanchor="right", font_size=11),
                      xaxis=dict(tickangle=-40, tickfont_size=11))
    der.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Fuente: Datacomex, país de origen, valor en € de los chips, 2015–2025.")


def diapositiva_p2(alto):
    """P2: la previsión de 2026 frente a los kg reales, con la respuesta a la pregunta."""
    import plotly.graph_objects as go
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#F2994A; margin:0'>Anexo · Línea futura · Previsión de la demanda</p>"
        "<h2 style='margin:0.1rem 0 0.8rem; padding:0'>Sí, con límites: previsión para 2026</h2>", unsafe_allow_html=True)
    d = leer("prevision_2026")
    real_2025 = d.loc[d["fecha"].dt.year == 2025, "kg_real"].sum()
    prev_2026 = d.loc[d["fecha"].dt.year == 2026, "combinacion"].sum()
    meses = d[(d["fecha"].dt.year == 2026) & d["kg_real"].notna()]
    prev_ea, real_ea = meses["combinacion"].sum(), meses["kg_real"].sum()
    error = (prev_ea / real_ea - 1) * 100

    izq, der = st.columns([1, 2], gap="large")
    tarjeta = ("<div style='background:#ECE9E2; border:1px solid #E2DED4; border-radius:12px; padding:16px 20px; "
               "margin-bottom:14px'><div style='color:#3D4A63'>{t}</div>"
               "<div style='font-size:2.4rem; font-weight:700; color:{c}; line-height:1.15'>{v}</div>"
               "<div style='color:#3D4A63; font-size:0.92rem'>{n}</div></div>")
    izq.markdown(
        tarjeta.format(t="Previsión 2026 (combinación)", v=f"{prev_2026 / 1e6:,.2f} M kg", c="#B4530F",
                       n=f"2025 real: {real_2025 / 1e6:,.2f} M kg")
        + tarjeta.format(t="Error en enero–agosto de 2026", v=f"{error:+.2f} %".replace("-", "−"), c="#14213D",
                         n=f"{prev_ea / 1e6:,.2f} M previstos frente a {real_ea / 1e6:,.2f} M kg reales (se queda corta)")
        + "<div style='background:#14213D; color:#F7F6F2; border-radius:12px; padding:18px 20px; line-height:1.5'>"
          "<b style='color:#F2994A'>Respuesta a P2:</b> la combinación es la más precisa (MASE 0.30 en 2026), pero se "
          "queda corta: conviene añadir <b style='color:#F2994A'>stock de seguridad</b> y revisarla cada mes."
          "<hr style='border:none; border-top:1px solid #2A3A5C; margin:12px 0'>"
          "<b style='color:#F2994A'>¿El machine learning mejora a los clásicos?</b> No: XGBoost (1.47) no supera a Holt-Winters (1.39) en las pruebas.</div>",
        unsafe_allow_html=True)

    with der.container(border=True):
        c_t, c_b = st.columns([3, 2])
        c_t.markdown("<p style='font-weight:700; font-size:1.15rem; color:#14213D; margin:0'>Kg de chips importados al "
                     "mes: real y previsión de 2026 (millones)</p>", unsafe_allow_html=True)
        vista_sel = c_b.radio("Vista", ["2025–2026 (zoom)", "2023–2026 (histórico)"], horizontal=True,
                              label_visibility="collapsed", key="vista_p2")
        desde = "2025-01-01" if vista_sel.startswith("2025") else "2023-01-01"
        v = d[d["fecha"] >= desde]
        fig = go.Figure()
        inicio_2026 = pd.Timestamp("2025-12-16")
        fig.add_vrect(x0=inicio_2026, x1=v["fecha"].max() + pd.Timedelta(days=15), fillcolor="#F2994A",
                      opacity=0.08, line_width=0, annotation_text="Horizonte 2026", annotation_position="top left",
                      annotation_font=dict(color="#B4530F", size=12))
        fig.add_vline(x=inicio_2026, line_dash="dot", line_color="#3D4A63")
        series = [("kg_real", "Real", "#14213D", "solid", 2.5, 6),
                  ("seasonal_naive", "Seasonal naive", "#9AA5B8", "dash", 1.8, 5),
                  ("holt_winters", "Holt-Winters", "#2A9D8F", "dot", 2, 5),
                  ("xgboost", "XGBoost", "#3A56C5", "dashdot", 1.8, 5),
                  ("combinacion", "Combinación (elegida)", "#F2552C", "solid", 3.5, 8)]
        for col, nombre, color, dash, ancho, punto in series:
            fig.add_scatter(x=v["fecha"], y=v[col] / 1e6, name=nombre, mode="lines+markers", showlegend=False,
                            line=dict(color=color, width=ancho, dash=dash), marker=dict(size=punto, color=color))
            # bolita de color para la leyenda (traza vacía, solo se ve en la leyenda)
            fig.add_scatter(x=[None], y=[None], name=nombre, mode="markers",
                            marker=dict(size=14, color=color, symbol="circle"))
        fig.update_layout(height=max(alto - 210, 360), margin=dict(t=10, b=10, l=10, r=10),
                          yaxis_title="Millones de kg", hovermode="x unified", plot_bgcolor="#FFFFFF",
                          legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, xanchor="left", font_size=12))
        marcas = pd.date_range(v["fecha"].min(), v["fecha"].max(), freq="2MS" if desde.startswith("2025") else "4MS")
        nombres = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
        fig.update_xaxes(tickvals=marcas, ticktext=[f"{nombres[m.month - 1]} {m.year}" for m in marcas], showgrid=False)
        fig.update_yaxes(gridcolor="#E9EDF2")
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Fuente: Datacomex (kg de chips por mes). Entrenamiento con 2015–2025; 2026 real hasta agosto (provisional).")


def diapositiva_mediana(alto):
    """Exploración: cómo se reparten los envíos (histograma del notebook), por qué la mediana y el criterio de pesos anómalos."""
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Exploración de los datos (EDA) · con Python</p>"
        "<h2 style='margin:0.2rem 0 0.6rem; padding:0'>¿Media o mediana? Cómo detectamos los pesos anómalos</h2>",
        unsafe_allow_html=True)
    src = imagen("eda/eda_paso4_histogramas")
    izq, der = st.columns([1.5, 1], gap="medium")
    with izq.container(border=True):
        st.markdown(
            "<div style='display:flex; justify-content:space-between; align-items:baseline; gap:8px; margin-bottom:6px'>"
            "<span style='font-weight:700; color:#14213D; font-size:1.1rem'>Valor y peso de cada envío de chips</span>"
            "<span style='font-size:0.8rem; color:#5B6478; white-space:nowrap'><span style='background:#14213D; "
            "color:#F7F6F2; font-weight:700; border-radius:5px; padding:2px 8px; margin-right:6px'>Fuente: Comext</span>"
            "📓 1_eda · Paso 4</span></div>"
            + (f"<img src='{src}' style='width:100%; border-radius:6px'>" if src else "")
            + "<div style='font-size:0.85rem; color:#5B6478; margin-top:4px'>Eje en escala logarítmica: 1 = 10, "
              "3 = 1,000, 6 = 1 millón.</div>", unsafe_allow_html=True)
    td = "padding:6px 10px; border-bottom:1px solid #E2DED4; text-align:right"
    th = "background:#14213D; color:#F7F6F2; padding:6px 10px; text-align:right; font-weight:600"
    der.markdown(
        "<div style='border-left:5px solid #14213D; background:#FFFFFF; border-radius:8px; padding:10px 14px; "
        "margin-bottom:10px'><div style='font-weight:700; color:#14213D; font-size:1.05rem'>Envíos muy desiguales</div>"
        "<div style='color:#3D4A63; font-size:0.98rem; line-height:1.45; margin-top:2px'>Hay envíos de pocos euros y otros "
        "de millones. Unos pocos envíos enormes tiran de la media hacia arriba:</div>"
        f"<table style='border-collapse:collapse; width:100%; font-size:0.95rem; margin-top:8px'><tr>"
        f"<th style='{th}; text-align:left'>Por envío</th><th style='{th}'>Media</th><th style='{th}'>Mediana</th></tr>"
        f"<tr><td style='{td}; text-align:left'>Valor</td><td style='{td}'>267,323.30 €</td><td style='{td}'>10,542.00 €</td></tr>"
        f"<tr><td style='{td}; text-align:left'>Peso</td><td style='{td}'>6,107.55 kg</td><td style='{td}'>42.00 kg</td></tr>"
        "</table><div style='font-size:0.8rem; color:#5B6478; margin-top:4px'>1_eda · Paso 4 · describe() de los chips</div></div>"
        "<div style='border-left:5px solid #14213D; background:#FFFFFF; border-radius:8px; padding:10px 14px'>"
        "<div style='font-weight:700; color:#14213D; font-size:1.05rem'>Por eso, la mediana</div>"
        "<div style='color:#3D4A63; font-size:0.98rem; line-height:1.45; margin-top:2px'>La mediana es el envío del medio: "
        "no se deja arrastrar por los valores extremos. Es la referencia para decidir qué es «normal».</div></div>",
        unsafe_allow_html=True)
    st.markdown(
        "<div style='border-left:5px solid #F2994A; background:#FFFFFF; border-radius:8px; padding:10px 14px; "
        "display:grid; grid-template-columns:1fr auto 1.25fr; gap:18px; align-items:center; margin-top:28px; margin-bottom:16px'>"
        "<div style='color:#3D4A63; font-size:0.95rem; line-height:1.45'><div style='font-weight:700; color:#14213D; "
        "font-size:1.05rem'>Criterio de los pesos anómalos (con la mediana)</div>Una función marca la fila si cumple los "
        "dos criterios a la vez:<br>1 · €/kg por debajo del 1 % de la mediana de su código.<br>2 · Peso más de 100 veces la "
        "mediana de su país y código.<br>No se borra: 11 filas en Datacomex, revisadas después.</div>"
        "<div style='font-size:2.4rem; font-weight:700; color:#F2994A; line-height:1'>→</div>"
        "<div style='font-family:\"Courier New\", monospace; font-size:0.8rem; line-height:1.45; background:#14213D; "
        "color:#F7F6F2; border-radius:6px; padding:8px 12px; white-space:pre; overflow:hidden'>"
        "<span style='color:#9AA5B8'># 2_modelo_datos · tarea 10 · marcar_peso_anomalo</span>\n"
        "criterio_1 = (d[\"peso_kg\"] &gt; 100_000) &amp; \\\n"
        "             (eur_kg &lt; 0.01 * eur_kg_mediano_codigo)\n"
        "criterio_2 = d[\"peso_kg\"] &gt; 100 * peso_mediano_serie\n"
        "d[\"peso_anomalo\"] = chips &amp; criterio_1 &amp; criterio_2</div></div>",
        unsafe_allow_html=True)


def diapositiva_eda(alto, parte=1):
    """Exploración (EDA) en dos diapositivas, cada una con un gráfico real del notebook 1_eda y su explicación al lado.
    parte=1: evolución mensual (Paso 6, Comext) · parte=2: origen frente a expedición (Paso 8, Datacomex y Comext)."""
    titulo = {1: "¿Cómo evolucionan las importaciones?", 2: "¿De dónde vienen los chips?",
              3: "Evolución anual en valor y en kg"}[parte]
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Exploración de los datos (EDA) · con Python</p>"
        f"<h2 style='margin:0.2rem 0 0.6rem; padding:0'>{titulo}</h2>", unsafe_allow_html=True)

    def grafico(col, fichero, paso, titulo, fuente, alto_img):
        """Captura del notebook con su fuente y su paso."""
        src = imagen(f"eda/{fichero}")
        with col.container(border=True):
            st.markdown(
                f"<div style='display:flex; justify-content:space-between; align-items:baseline; gap:8px; margin-bottom:6px'>"
                f"<span style='font-weight:700; color:#14213D; font-size:1.1rem'>{titulo}</span>"
                f"<span style='font-size:0.8rem; color:#5B6478; white-space:nowrap'>"
                f"<span style='background:#14213D; color:#F7F6F2; font-weight:700; border-radius:5px; padding:2px 8px; "
                f"margin-right:6px'>Fuente: {fuente}</span>📓 1_eda · {paso}</span></div>"
                + (f"<div style='text-align:center; background:#FFFFFF; border-radius:6px'><img src='{src}' "
                   f"style='max-width:100%; max-height:{alto_img}px; border-radius:6px'></div>" if src else ""),
                unsafe_allow_html=True)

    def explicacion(col, bloques):
        """Bloques de texto al lado del gráfico: (título corto, texto)."""
        col.markdown("".join(
            f"<div style='border-left:5px solid {color}; background:#FFFFFF; border-radius:8px; padding:10px 14px; "
            f"margin-bottom:10px'><div style='font-weight:700; color:#14213D; font-size:1.05rem'>{t}</div>"
            f"<div style='color:#3D4A63; font-size:0.98rem; line-height:1.45; margin-top:2px'>{x}</div></div>"
            for t, x, color in bloques), unsafe_allow_html=True)

    izq, der = st.columns([1.75, 1], gap="medium")
    if parte == 1:
        grafico(izq, "eda_paso6_evolucion_mensual", "Paso 6", "Evolución mensual: chips (izquierda) y fotovoltaica (derecha)",
                "Comext", int(alto * 0.9))
        explicacion(der, [
            ("El salto de 2022", "En 2022 el valor de los chips da un salto y no vuelve atrás: lo medimos con el "
             "valor anual. Hay que comparar antes y después de la crisis.", "#14213D"),
            ("Un peso imposible", "El pico de diciembre de 2024 es Alemania: 30.44 M kg a 0.14 €/kg. Va en escala "
             "logarítmica para que no aplaste el resto. Se marca con una columna booleana (cómo lo detecto, en la siguiente).", "#F2994A"),
            ("La fotovoltaica, por su cuenta", "Sigue el boom del autoconsumo solar: crece con la crisis energética "
             "y las ayudas de 2022, y cae al bajar el precio de la luz y de los paneles.", "#9AA5B8"),
            ("Conclusión", "Chips y fotovoltaica no se comportan igual: por eso los analizamos por separado.",
             "#14213D")])
    elif parte == 3:
        grafico(izq, "eda_paso8_valor_anual", "Paso 8", "Valor y peso de los chips importados por año",
                "Datacomex", int(alto * 0.95))
        kpi = ("<div style='flex:1; text-align:center'><div style='color:#F2994A; font-size:2.3rem; font-weight:800; "
               "line-height:1.1'>{v}</div><div style='color:#F7F6F2; font-size:0.95rem; margin-top:4px'>{t}</div></div>")
        der.markdown(
            "<div style='background:#14213D; border-radius:10px; padding:14px 16px; margin-bottom:10px'>"
            "<div style='color:#C9D1E0; font-size:0.9rem; text-align:center; margin-bottom:6px'>2025 frente a 2020</div>"
            "<div style='display:flex; gap:10px'>" + kpi.format(v="+76.51 %", t="valor") + kpi.format(v="+30.56 %", t="kg")
            + "</div></div>", unsafe_allow_html=True)
        explicacion(der, [
            ("El salto de 2022", "Desde 2020 (barra naranja), el valor casi se duplica (+96.49 %) y los kg casi se "
             "cuadruplican (+270.10 %): es el acopio tras la crisis.", "#F2994A"),
            ("Después", "En 2025 los kg casi vuelven al nivel de 2020, pero el valor se queda muy arriba: cada kg "
             "cuesta más.", "#14213D"),
            ("Conclusión", "Hay que comparar antes y después de 2022. Los kg van en bruto: los pesos anómalos se marcan "
             "en el modelo de datos.", "#14213D")])
    else:
        grafico(izq, "eda_paso8_origen_expedicion", "Paso 8", "Origen frente a expedición",
                "Datacomex y Comext", int(alto * 0.9))
        explicacion(der, [
            ("Dos formas de contar el país", "Comext (gris) dice desde dónde se envía; Datacomex (naranja), "
             "dónde se fabricó.", "#9AA5B8"),
            ("Alemania envía, Asia fabrica", "Alemania baja del 37.78 % al 26.67 % al mirar dónde se fabrica; China "
             "sube del 6.79 % al 14.01 %, Taiwán del 1.78 % al 4.30 % y Malasia del 1.30 % al 3.90 %.", "#F2994A"),
            ("Conclusión", "El país que envía no es el que fabrica: por eso medimos por país de origen, con "
             "Datacomex.", "#14213D")])


def diapositiva_p2_datos(alto):
    """P2: los datos con los que contamos: división entrenamiento / comprobación y las tres etapas de la serie."""
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Anexo · Línea futura · Previsión de la demanda</p>"
        "<h2 style='margin:0.2rem 0 0.6rem; padding:0'>Los datos con los que contamos</h2>", unsafe_allow_html=True)
    d = leer("prevision_2026")
    d = d[d["kg_real"].notna()]
    anual = d.groupby(d["fecha"].dt.year)["kg_real"].agg(["sum", "count"])
    anual["M"] = anual["sum"] / 1e6
    n_total, n_train = len(d), int((d["fecha"].dt.year <= 2025).sum())
    n_test = n_total - n_train

    def etapa(a):
        return "2015–2021 · estable" if a <= 2021 else "2022–2024 · pico" if a <= 2024 else "2025 · enfriamiento" if a == 2025 else "2026 · comprobación"

    colores = {"2015–2021 · estable": "#9AA5B8", "2022–2024 · pico": NARANJA, "2025 · enfriamiento": "#3D5A80",
               "2026 · comprobación": "#C9C3B5"}
    rango = lambda a, b: f"{anual.loc[a:b, 'M'].min():,.2f} – {anual.loc[a:b, 'M'].max():,.2f}"

    alto_fig = max(alto - 220, 340)   # gráfico más contenido
    alto_bloque = alto_fig + 40      # mismo alto que el título del gráfico + el gráfico: la columna izquierda llega hasta abajo
    izq, der = st.columns([1, 1.15], gap="large")
    izq.markdown(
        f"<div style='min-height:{alto_bloque}px; display:flex; flex-direction:column; justify-content:space-between; gap:16px; font-size:1.05rem'><div>"
        f"<p style='margin:0 0 0.7rem; color:#2A3550; line-height:1.5'><b>{n_total} meses</b> de kg de chips importados "
        "(enero de 2015 – agosto de 2026), sin los pesos anómalos.</p>"
        "<div style='display:flex; border-radius:8px; overflow:hidden; font-size:0.95rem; font-weight:600'>"
        f"<div style='flex:{n_train}; background:#14213D; color:#F7F6F2; padding:12px 16px'>Entrenamiento · 2015–2025<br>"
        f"<span style='font-weight:400'>{n_train} meses: los modelos aprenden</span></div>"
        f"<div style='flex:{max(n_test * 4, 1)}; background:#F2994A; color:#14213D; padding:12px 16px'>Comprobación<br>"
        f"<span style='font-weight:400'>ene–ago 2026 · {n_test} meses</span></div></div></div>"
        "<div><p style='margin:0 0 0.7rem; font-weight:700; color:#14213D'>Tres etapas muy distintas (millones de kg al año)</p>"
        "<div style='display:grid; gap:12px'>"
        f"<div style='border-left:6px solid #9AA5B8; background:#F1EFE9; padding:12px 16px; line-height:1.4'><b>2015–2021 · estable:</b> {rango(2015, 2021)}</div>"
        f"<div style='border-left:6px solid #F2994A; background:#F1EFE9; padding:12px 16px; line-height:1.4'><b>2022–2024 · pico:</b> {rango(2022, 2024)}, "
        "por las tensiones en la cadena de suministro</div>"
        f"<div style='border-left:6px solid #3D5A80; background:#F1EFE9; padding:12px 16px; line-height:1.4'><b>2025 · enfriamiento:</b> {anual.loc[2025, 'M']:,.2f}</div>"
        "</div></div>"
        "<div style='background:#14213D; color:#F7F6F2; border-radius:8px; padding:16px 20px; line-height:1.5'>"
        "La serie no es plana: un periodo estable, un pico extraordinario y una bajada. "
        "<b style='color:#F2994A'>Por eso predecir es exigente.</b></div></div>", unsafe_allow_html=True)

    t = anual.reset_index().rename(columns={"fecha": "anio"})
    t["etapa"] = t["anio"].map(etapa)
    t["texto"] = t.apply(lambda r: f"{r['M']:,.2f}" + (" (ene–ago)" if r["anio"] == 2026 else ""), axis=1)
    fig = px.bar(t, x="anio", y="M", color="etapa", color_discrete_map=colores, text="texto",
                 labels={"anio": "", "M": "Millones de kg", "etapa": ""})
    fig.update_traces(textposition="outside", textfont_size=12, cliponaxis=False)
    fig.update_xaxes(dtick=1)
    fig.update_yaxes(range=[0, t["M"].max() * 1.15])
    fig.update_layout(height=alto_fig, margin=dict(t=10, b=10, l=10, r=10),
                      legend=dict(orientation="h", yanchor="top", y=-0.08, x=0.5, xanchor="center", font_size=12))
    der.markdown("<p style='font-weight:700; color:#14213D; margin:0'>Kg de chips importados por año "
                 "(millones)</p>", unsafe_allow_html=True)
    der.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Fuente: Datacomex, kg de chips por mes (peso_kg_serie: sin los pesos anómalos). 2026: datos provisionales.")


def diapositiva_p3(alto):
    """P3: el reparto propuesto frente a la situación actual, con la respuesta a la pregunta."""
    import plotly.graph_objects as go
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Resolvemos las preguntas · Paso 3 · Repartir</p>"
        "<h2 style='margin:0.2rem 0 0.1rem; padding:0'><span style='color:#F2994A'>P2 ·</span> ¿Hay proveedores alternativos y fiables?</h2>"
        "<p style='margin:0 0 0.6rem; font-size:1.25rem; font-weight:600; color:#B4530F'>Repartir los 17.02 M kg de 2025 con reglas claras</p>", unsafe_allow_html=True)
    f = leer("reparto_propuesto")
    asia = f["region"] == "Asia"
    hhi = lambda x: ((x / x.sum() * 100) ** 2).sum()
    nivel = lambda h: "baja" if h < 1500 else "moderada" if h < 1800 else "alta" if h < 2500 else "muy alta"
    asia_hoy = f.loc[asia, "kg_actual"].sum() / f["kg_actual"].sum() * 100
    asia_prop = f.loc[asia, "kg_final"].sum() / f["kg_final"].sum() * 100
    h_hoy, h_prop = hhi(f["kg_actual"]), hhi(f["kg_final"])
    sobrecoste = (f["coste_final_eur"].sum() / f["coste_actual_eur"].sum() - 1) * 100
    mayor = f.loc[f["kg_final"].idxmax()]

    izq, der = st.columns([1, 2], gap="large")
    tarjeta = ("<div style='background:#ECE9E2; border:1px solid #E2DED4; border-radius:12px; padding:14px 20px; "
               "margin-bottom:12px'><div style='color:#3D4A63'>{t}</div>"
               "<div style='font-size:2rem; font-weight:700; color:{c}; line-height:1.2'>{v}</div>"
               "<div style='color:#3D4A63; font-size:0.9rem'>{n}</div></div>")
    izq.markdown(
        tarjeta.format(t="Peso de Asia (% de los kg)", v=f"{asia_hoy:.2f} % → {asia_prop:.2f} %", c="#B4530F",
                       n="hoy → propuesta")
        + tarjeta.format(t="Concentración (HHI en kg)", v=f"{h_hoy:,.2f} → {h_prop:,.2f}", c="#14213D",
                         n=f"de {nivel(h_hoy)} a {nivel(h_prop)}")
        + tarjeta.format(t="Coste de diversificar", v=f"+{sobrecoste:.2f} %", c="#14213D",
                         n="frente a comprar como hoy")
        + "<div style='background:#14213D; color:#F7F6F2; border-radius:12px; padding:16px 20px; line-height:1.5'>"
          "<b style='color:#F2994A'>Reglas del reparto:</b><br>· Cada país recibe kg en proporción a su puntuación.<br>"
          "· Ningún país pasa del <b style='color:#F2994A'>40 %</b> de los kg.<br>"
          "· Asia, como máximo el <b style='color:#F2994A'>15 %</b>.<br>"
          "· A nadie se le pide más de lo que ya envía (capacidad).</div>", unsafe_allow_html=True)

    top = f.sort_values("kg_final", ascending=False).head(10).iloc[::-1]
    etiquetas = [f"{p}  ·  Asia" if r == "Asia" else p for p, r in zip(top["pais"], top["region"])]
    with der.container(border=True):
        st.markdown("<p style='font-weight:700; font-size:1.15rem; color:#14213D; margin:0'>Kg al año por país: hoy "
                    "frente a la propuesta (10 primeros, millones)</p>", unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_bar(y=etiquetas, x=top["kg_actual"] / 1e6, name="Hoy", orientation="h", marker_color="#C9C3B5")
        fig.add_bar(y=etiquetas, x=top["kg_final"] / 1e6, name="Propuesta", orientation="h", marker_color=NARANJA,
                    text=(top["kg_final"] / 1e6).map("{:.2f}".format), textposition="outside", cliponaxis=False)
        fig.add_vline(x=0.40 * f["kg_final"].sum() / 1e6, line_dash="dot", line_color="#3D4A63",
                      annotation_text="tope 40 %", annotation_position="top")
        fig.update_layout(barmode="group", height=max(alto - 210, 360), margin=dict(t=30, b=10, l=10, r=30),
                          plot_bgcolor="#FFFFFF", xaxis_title="Millones de kg al año",
                          legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, xanchor="left", font_size=13,
                                      itemclick=False, itemdoubleclick=False))
        fig.update_xaxes(gridcolor="#E9EDF2")
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Fuente: Datacomex, país de origen; propuesta final de 3_analisis.ipynb, paso 6 (demanda real de 2025, tope del 40 % por país y Asia "
               "≤ 15 %). «Hoy» = los mismos kg con las cuotas reales de 2023–2025. Valoración: kg × €/kg mediano.")



def diapositiva_dilema(alto):
    """P2: el dilema de Asia, interactivo. Las cifras de cada escenario salen de escenarios_asia.csv (3_analisis, paso 6)."""
    e = leer("escenarios_asia")
    nombres = {"situación actual": "Hoy", "sin tope para Asia": "Sin tope", "sin tope para Asia (paso 8)": "Sin tope"}
    e["etiqueta"] = e["escenario"].map(lambda x: nombres.get(x, x.replace("Asia ", "")))
    nivel = lambda h: "baja" if h < 1500 else "moderada" if h < 1800 else "alta" if h < 2500 else "muy alta"
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Resolvemos las preguntas · El dilema y la decisión</p>"
        "<h2 style='margin:0.2rem 0 0.1rem; padding:0'><span style='color:#F2994A'>P2 ·</span> ¿Hay proveedores alternativos y fiables?</h2>"
        "<p style='margin:0 0 0.3rem; font-size:1.25rem; font-weight:600; color:#B4530F'>Reducir Asia concentra en Alemania</p>",
        unsafe_allow_html=True)
    elegido = st.select_slider("Tope para Asia (mueve el selector)", options=list(e["etiqueta"]), value="≤ 15 %")
    r = e.loc[e["etiqueta"] == elegido].iloc[0]
    hoy = e.iloc[0]

    tarjeta = ("<div style='background:#ECE9E2; border:1px solid #E2DED4; border-radius:12px; padding:12px 18px'>"
               "<div style='color:#3D4A63; font-size:0.95rem'>{t}</div>"
               "<div style='font-size:1.9rem; font-weight:700; color:{c}; line-height:1.2'>{v}</div>"
               "<div style='color:#3D4A63; font-size:0.85rem'>{n}</div></div>")
    cols = st.columns(4)
    cols[0].markdown(tarjeta.format(t="Asia (% de los kg)", v=f"{r['asia_kg_%']:.2f} %", c="#B4530F",
                                    n=f"hoy {hoy['asia_kg_%']:.2f} %"), unsafe_allow_html=True)
    cols[1].markdown(tarjeta.format(t="País con más kg", v=f"{r['cuota_max_kg_%']:.2f} %", c="#14213D",
                                    n=f"{r['pais_max']} (sin tope: compra actual)" if r["escenario"] == "situación actual"
                                    else f"{r['pais_max']} (tope 40 %)"), unsafe_allow_html=True)
    cols[2].markdown(tarjeta.format(t="Concentración (HHI en kg)", v=f"{r['hhi_kg']:,.2f}", c="#14213D",
                                    n=f"{nivel(r['hhi_kg'])}"), unsafe_allow_html=True)
    cubre = "" if r["cubierto_%"] >= 99.99 else f" · solo cubre el {r['cubierto_%']:.2f} %"
    cols[3].markdown(tarjeta.format(t="Coste frente a hoy", v=f"{r['coste_frente_a_hoy_%']:+.2f} %", c="#14213D",
                                    n=f"{r['coste_M_eur']:,.2f} M€{cubre}"), unsafe_allow_html=True)

    filas = "".join(
        f"<tr style='{'background:#FBE3CC; font-weight:700' if x['etiqueta'] == elegido else ''}'>"
        f"<td style='padding:6px 12px'>{x['etiqueta']}{' ★' if x['escenario'] == 'Asia ≤ 15 %' else ''}</td>"
        f"<td style='padding:6px 12px; text-align:right'>{x['asia_kg_%']:.2f} %</td>"
        f"<td style='padding:6px 12px; text-align:right'>{x['pais_max']} {x['cuota_max_kg_%']:.2f} %</td>"
        f"<td style='padding:6px 12px; text-align:right'>{x['hhi_kg']:,.2f}</td>"
        f"<td style='padding:6px 12px; text-align:right'>{x['coste_frente_a_hoy_%']:+.2f} %</td>"
        f"<td style='padding:6px 12px; text-align:right'>{x['cubierto_%']:.2f} %</td></tr>"
        for _, x in e.iterrows())
    cab = "".join(f"<th style='padding:8px 12px; text-align:{a}'>{t}</th>" for t, a in
                  [("Escenario", "left"), ("Asia (% kg)", "right"), ("País con más kg", "right"), ("HHI en kg", "right"),
                   ("Coste frente a hoy", "right"), ("Demanda cubierta", "right")])
    st.markdown(
        "<table style='width:100%; border-collapse:collapse; margin-top:14px; background:#FFFFFF; font-size:1rem'>"
        f"<tr style='background:#14213D; color:#F7F6F2'>{cab}</tr>{filas}</table>", unsafe_allow_html=True)

    f15 = e.loc[e["escenario"] == "Asia ≤ 15 %"].iloc[0]
    f5 = e.loc[e["escenario"] == "Asia ≤ 5 %"].iloc[0]
    st.markdown(
        "<div style='background:#14213D; color:#F7F6F2; border-radius:12px; padding:14px 20px; margin-top:14px; line-height:1.5'>"
        f"<b style='color:#F2994A'>Decisión: Asia ≤ 15 %.</b> Asia baja del {hoy['asia_kg_%']:.2f} % al {f15['asia_kg_%']:.2f} % "
        f"de los kg y ningún país pasa del 40 %, aunque Alemania sube al {f15['cuota_max_kg_%']:.2f} % y el HHI queda justo en "
        f"el límite de concentración alta ({f15['hhi_kg']:,.2f}). Con Asia ≤ 5 % solo se cubre el {f5['cubierto_%']:.2f} % de la demanda.<br>"
        "<b style='color:#F2994A'>Respuesta a P2:</b> sí hay alternativas, pero son pequeñas: falta capacidad de fabricación "
        f"fuera de Asia, que es lo que buscan el PERTE Chip y la Chips Act. Diversificar cuesta un {f15['coste_frente_a_hoy_%']:.2f} % más.</div>",
        unsafe_allow_html=True)
    st.caption("Fuente: Datacomex, país de origen; escenarios de 3_analisis.ipynb, paso 6 (demanda real de 2025: 17.02 M kg).")


def diapositiva_xyz(alto, parte=1):
    """P2 · Paso 1 en dos diapositivas: parte=1, el cálculo (tabla interactiva de los 146 países);
    parte=2, el gráfico de dispersión de 3_analisis, Paso 4."""
    sub = "El cálculo: importancia (ABC) y estabilidad (XYZ) de los 146 países" if parte == 1 else \
          "El gráfico: dónde queda cada país"
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#B4530F; margin:0'>Resolvemos las preguntas · Paso 1 · Segmentar</p>"
        "<h2 style='margin:0.2rem 0 0.1rem; padding:0'><span style='color:#F2994A'>P2 ·</span> ¿Hay proveedores alternativos y fiables?</h2>"
        f"<p style='margin:0 0 0.6rem; font-size:1.25rem; font-weight:600; color:#B4530F'>{sub}</p>",
        unsafe_allow_html=True)
    caja = ("<div style='border-left:5px solid {c}; background:#FFFFFF; border-radius:8px; padding:10px 14px; "
            "margin-bottom:10px'><div style='font-weight:700; color:#14213D; font-size:1.05rem'>{t}</div>"
            "<div style='color:#3D4A63; font-size:0.97rem; line-height:1.45; margin-top:2px'>{x}</div></div>")
    if parte == 1:
        izq, der = st.columns([1.9, 1], gap="large")
        prov = leer("proveedores_puntuados").sort_values("cuota", ascending=False)
        t = pd.DataFrame({
            "País": prov["pais"], "Región": prov["region"],
            "Valor M€": prov["valor_eur"] / 1e6, "Cuota %": prov["cuota"],
            "Acum. %": prov["cuota_acumulada"], "ABC": prov["clase_abc"],
            "Meses": prov["meses_con_importacion"], "t/mes": prov["kg_medio_mes"] / 1000,
            "CV %": prov["cv"], "XYZ": prov["clase_xyz"], "Clase": prov["clase"]})
        num = st.column_config.NumberColumn
        izq.markdown(
            "<div style='margin-bottom:4px'>"
            "<span style='font-size:0.8rem; color:#5B6478; "
            "white-space:nowrap'><span style='background:#14213D; color:#F7F6F2; font-weight:700; border-radius:5px; "
            "padding:2px 8px; margin-right:6px'>Fuente: Datacomex</span>📓 3_analisis · Paso 4</span></div>",
            unsafe_allow_html=True)
        izq.dataframe(t, hide_index=True, height=max(alto - 85, 425), width="content", column_config={
            "País": st.column_config.TextColumn(width=130),
            "Región": st.column_config.TextColumn(width=60),
            "Valor M€": num(format="%.2f", width=80), "Cuota %": num(format="%.2f", width=70),
            "Acum. %": num(format="%.2f", width=70), "ABC": st.column_config.TextColumn(width=45),
            "Meses": num(format="%d", width=60, help="Meses con envío, de 36"),
            "t/mes": num(format="%.2f", width=70, help="Toneladas medias al mes"),
            "CV %": num(format="%.2f", width=70), "XYZ": st.column_config.TextColumn(width=45),
            "Clase": st.column_config.TextColumn(width=55)})
        der.markdown(
            "<div style='height:1.7rem'></div>"   # mismo hueco que la etiqueta de la fuente: alinea con la tabla
            + caja.format(c="#14213D", t="ABC · importancia (€)",
                        x="Cuota de cada país en el valor, ordenada de mayor a menor. Según la acumulada: "
                          "<b>A</b> hasta el 80 %, <b>B</b> hasta el 95 %, <b>C</b> el resto.")
            + caja.format(c="#14213D", t="XYZ · estabilidad (kg al mes)",
                          x="<span style='display:inline-block; background:#E9E6DD; border-radius:6px; padding:2px 10px; "
                            "font-weight:700; color:#14213D'>CV = desviación típica ÷ media</span><br>"
                            "de los kg que llegan cada mes (36 meses; un mes sin envíos cuenta como 0). "
                            "Cuanto más alto, más irregular.")
            + caja.format(c="#F2994A", t="Umbrales",
                          x="<b>X</b> ≤ 50 % estable · <b>Y</b> 50–100 % variable · <b>Z</b> &gt; 100 % irregular. "
                            "Adaptados: con los de almacén (10 % y 25 %) todos serían Z.")
            + caja.format(c="#F2994A", t="Resultado",
                          x="ABC: 8 A, 10 B y 128 C. XYZ: 2 X, 18 Y y 126 Z. Las dos letras juntas forman la clase."),
            unsafe_allow_html=True)
        return
    izq, der = st.columns([1.6, 1], gap="large")
    src = imagen("analisis/abc_xyz_dispersion")
    with izq.container(border=True):
        st.markdown(
            "<div style='display:flex; justify-content:space-between; align-items:baseline; gap:8px; margin-bottom:6px'>"
            "<span style='font-weight:700; color:#14213D; font-size:1.1rem'>Importancia frente a estabilidad, 2023–2025 "
            "(gráfico de dispersión)</span><span style='font-size:0.8rem; color:#5B6478; white-space:nowrap'>"
            "<span style='background:#14213D; color:#F7F6F2; font-weight:700; border-radius:5px; padding:2px 8px; "
            "margin-right:6px'>Fuente: Datacomex</span>📓 3_analisis · Paso 4</span></div>"
            + (f"<div style='text-align:center; background:#FFFFFF'><img src='{src}' style='max-width:100%; "
               f"max-height:{max(alto - 150, 360)}px'></div>" if src else "Falta la imagen"),
            unsafe_allow_html=True)
    der.markdown(
        caja.format(c="#14213D", t="Cómo se lee",
                    x="Cada punto es un país de la tabla: hacia la derecha, más importante (cuota); hacia arriba, más "
                      "irregular (CV). El recuadro del gráfico explica los tramos X, Y y Z. Ejes en escala logarítmica.")
        + caja.format(c="#F2994A", t="Taiwán, abajo (X)",
                      x="CV 39.39 %: el más estable de los importantes (AX).")
        + caja.format(c="#F2994A", t="Alemania, en medio (Y)",
                      x="CV 79.97 %: nuestro primer proveedor es variable, pero no irregular (AY).")
        + caja.format(c="#F2994A", t="China, arriba (Z)",
                      x="CV 187.24 % (AZ): unos pocos envíos muy pesados y baratos disparan sus kg en algunos meses.")
        + caja.format(c="#9AA5B8", t="Los grises",
                      x="Los 128 países C: poco importantes y, casi todos, irregulares."),
        unsafe_allow_html=True)

def _cabecera_p3():
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#F2994A; margin:0'>Resolvemos las preguntas · P3</p>"
        "<h2 style='margin:0.1rem 0 0.4rem; padding:0'>¿Hay proveedores alternativos y fiables?</h2>",
        unsafe_allow_html=True)


def diapositiva_p3_a(alto):
    """P3 (1 de 2): matriz ABC-XYZ y puntuación de los candidatos (lo mismo que la página de Proveedores)."""
    import pandas as pd
    _cabecera_p3()
    proveedores = leer("proveedores_puntuados")
    st.markdown("**Matriz ABC-XYZ:** importancia (ABC, €) frente a estabilidad (XYZ, CV de los kg mensuales). "
                "Países de origen, enero 2023 – diciembre 2025.")
    col_a, col_b = st.columns([2, 1])
    fig = px.scatter(proveedores, x="cuota", y="cv", color="region", hover_name="pais", log_x=True, log_y=True,
                     color_discrete_map={**COLORES_REGION, "no especificado": "grey"},
                     hover_data={"clase": True, "cuota": ":.2f", "cv": ":.2f", "region": False},
                     labels={"cuota": "% del valor 2023–2025 (escala log)", "cv": "CV de los kg mensuales (%, escala log)",
                             "region": "Región"})
    for umbral in (50, 100):
        fig.add_hline(y=umbral, line_dash="dot", line_color="grey")
    fig.update_xaxes(tickvals=[0.0001, 0.001, 0.01, 0.1, 1, 10], ticktext=["0.0001", "0.001", "0.01", "0.1", "1", "10"])
    fig.update_yaxes(tickvals=[10, 25, 50, 100, 250, 500], ticktext=["10", "25", "50", "100", "250", "500"])
    fig.update_layout(height=max((alto - 200) // 2, 260), margin=dict(t=10, b=10, l=10, r=10))
    col_a.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    matriz = pd.crosstab(proveedores["clase_abc"], proveedores["clase_xyz"], margins=True, margins_name="total")
    matriz.index.name, matriz.columns.name = "ABC", "XYZ"
    col_b.dataframe(matriz, width="stretch")
    col_b.markdown("- **A / B / C:** primer 80 % del valor / hasta el 95 % / resto.\n"
                   "- **X / Y / Z:** CV ≤ 50 % estable / 50–100 % variable / > 100 % irregular.\n"
                   "- **AX:** Taiwán · **AZ (crítico):** China · **BX:** Tailandia.")

    st.markdown("**Puntuación ponderada de los 24 candidatos (A + B + CY):** cada criterio en percentil y al 25 %: "
                "volumen, estabilidad, coste y riesgo de región (UE = 1, resto = 0.5, Asia = 0).")
    candidatos = proveedores[proveedores["candidato"]].sort_values("puntuacion", ascending=False)
    st.dataframe(candidatos[["posicion", "pais", "region", "clase", "kg_medio_mes", "cv", "eur_kg_mediano", "puntuacion"]],
                 hide_index=True, width="stretch", height=max((alto - 200) // 2, 240),
                 column_config={"posicion": "Puesto", "pais": "País", "region": "Región", "clase": "Clase",
                                "kg_medio_mes": st.column_config.NumberColumn("Kg medios al mes", format="%,.2f"),
                                "cv": st.column_config.NumberColumn("CV (%)", format="%.2f"),
                                "eur_kg_mediano": st.column_config.NumberColumn("€/kg mediano", format="%,.2f"),
                                "puntuacion": st.column_config.ProgressColumn("Puntuación (0–100)", format="%.2f",
                                                                             min_value=0, max_value=100)})


def diapositiva_p3_b(alto):
    """P3 (2 de 2): reparto de la demanda con topes, el dilema de Asia y la respuesta (lo mismo que la página)."""
    import pandas as pd
    _cabecera_p3()
    proveedores = leer("proveedores_puntuados")
    demanda = leer("prevision_2026")["combinacion"].sum()
    candidatos = proveedores[proveedores["candidato"]].sort_values("puntuacion", ascending=False)
    tope, tope_asia = 0.40, 0.15                     # propuesta final (decisión del 17 nov)
    c = candidatos.set_index("pais").copy()
    c["limite_kg"] = np.minimum(c["kg_medio_mes"] * 12, tope * demanda)
    asia = c["region"] == "Asia"

    def reparto_proporcional(c, demanda):
        asignado = pd.Series(0.0, index=c.index)
        libres = list(c.index)
        pendiente = demanda
        while pendiente > 1 and libres:
            parte = c.loc[libres, "puntuacion"] / c.loc[libres, "puntuacion"].sum() * pendiente
            excede = parte > c.loc[libres, "limite_kg"] - asignado[libres]
            if excede.any():
                for pais in parte[excede].index:
                    pendiente -= c.loc[pais, "limite_kg"] - asignado[pais]
                    asignado[pais] = c.loc[pais, "limite_kg"]
                    libres.remove(pais)
            else:
                asignado[libres] += parte
                pendiente = 0
        return asignado

    def reparto_con_tope_asia(c, demanda, tope_asia):
        sin_tope = reparto_proporcional(c, demanda)
        cupo_asia = min(sin_tope[asia].sum(), tope_asia * demanda)
        asignado = pd.Series(0.0, index=c.index)
        asignado[asia] = reparto_proporcional(c[asia], cupo_asia)
        asignado[~asia] = reparto_proporcional(c[~asia], demanda - cupo_asia)
        return asignado

    hhi = lambda x: ((x / x.sum() * 100) ** 2).sum()
    c["kg_propuestos"] = reparto_con_tope_asia(c, demanda, tope_asia)
    c["kg_actual"] = c["kg_medio_mes"] / c["kg_medio_mes"].sum() * demanda
    coste_prop = (c["kg_propuestos"] * c["eur_kg_mediano"]).sum()
    coste_act = (c["kg_actual"] * c["eur_kg_mediano"]).sum()
    eur_prop = c["kg_propuestos"] * c["eur_kg_mediano"]
    eur_act = c["kg_actual"] * c["eur_kg_mediano"]

    st.markdown(f"**Reparto de la demanda prevista para 2026 ({fmt(demanda / 1e6)} M kg):** tope del 40 % por país y "
                "Asia ≤ 15 % de los kg.")
    m = st.columns(7)
    m[0].metric("Asia (% kg)", f"{fmt(c.loc[asia, 'kg_propuestos'].sum() / demanda * 100)} %",
                f"hoy: {fmt(c.loc[asia, 'kg_actual'].sum() / demanda * 100)} %", delta_color="off", delta_arrow="off")
    m[1].metric(f"Más kg ({c['kg_propuestos'].idxmax()})", f"{fmt(c['kg_propuestos'].max() / demanda * 100)} %",
                f"hoy: {fmt(c['kg_actual'].max() / demanda * 100)} %", delta_color="off", delta_arrow="off")
    m[2].metric("HHI en kg", fmt(hhi(c["kg_propuestos"])), f"hoy: {fmt(hhi(c['kg_actual']))}",
                delta_color="off", delta_arrow="off")
    m[3].metric("Asia (% €)", f"{fmt(eur_prop[asia].sum() / coste_prop * 100)} %",
                f"hoy: {fmt(eur_act[asia].sum() / coste_act * 100)} %", delta_color="off", delta_arrow="off")
    m[4].metric("HHI en €", fmt(hhi(eur_prop)), f"hoy: {fmt(hhi(eur_act))}", delta_color="off", delta_arrow="off")
    m[5].metric("Coste", f"{fmt(coste_prop / 1e6)} M€", f"hoy: {fmt(coste_act / 1e6)} M€",
                delta_color="off", delta_arrow="off")
    m[6].metric("Diversificar", f"{coste_prop / coste_act * 100 - 100:+.2f} %")

    izq, der = st.columns([3, 2], gap="large")
    grafico = (c[["region", "kg_actual", "kg_propuestos"]].reset_index()
               .melt(id_vars=["pais", "region"], var_name="escenario", value_name="kg"))
    grafico["escenario"] = grafico["escenario"].map({"kg_actual": "Situación actual", "kg_propuestos": "Propuesta"})
    grafico["millones_kg"] = grafico["kg"] / 1e6
    orden = c.sort_values("kg_propuestos", ascending=False).index.tolist()
    fig_r = px.bar(grafico, x="pais", y="millones_kg", color="escenario", barmode="group",
                   category_orders={"pais": orden}, color_discrete_sequence=[GRIS_AZUL, NARANJA],
                   labels={"pais": "", "millones_kg": "Millones de kg", "escenario": ""})
    fig_r.add_hline(y=tope * demanda / 1e6, line_dash="dot", line_color="grey", annotation_text="tope 40 %")
    fig_r.update_layout(height=max(alto - 330, 300), margin=dict(t=10, b=10, l=10, r=10),
                        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=1, xanchor="right"))
    izq.plotly_chart(fig_r, width="stretch", config={"displayModeBar": False})

    filas = []
    for t in [1.0, 0.20, 0.15, 0.10, 0.05]:
        kg = reparto_con_tope_asia(c, demanda, t)
        filas.append({"Tope Asia": "sin tope" if t == 1.0 else f"{t * 100:.0f} %",
                      "Asia (% kg)": kg[asia].sum() / demanda * 100,
                      "Más kg (%)": kg.max() / demanda * 100,
                      "HHI kg": hhi(kg),
                      "Coste (%)": ((kg * c["eur_kg_mediano"]).sum() / coste_act - 1) * 100})
    der.markdown("**El dilema:** reducir Asia concentra en otros países")
    der.dataframe(pd.DataFrame(filas), hide_index=True, width="stretch",
                  column_config={k: st.column_config.NumberColumn(k, format="%.2f") for k in
                                 ["Asia (% kg)", "Más kg (%)", "HHI kg", "Coste (%)"]})

    final = leer("reparto_propuesto")
    asia_f = final["region"] == "Asia"
    st.info("**H3 se confirma con matices:** hay proveedores alternativos para repartir la demanda y reducir la "
            f"concentración (HHI en kg {fmt(hhi(final['kg_actual']))} → {fmt(hhi(final['kg_final']))}), pero son "
            f"pequeños y diversificar encarece la compra (+{fmt((final['coste_final_eur'].sum() / final['coste_actual_eur'].sum() - 1) * 100)} %). "
            "Para reducir más Asia hay que concentrar en Alemania: falta capacidad de fabricación fuera de Asia "
            "(PERTE Chip y Chips Act).")


def _datos_caso():
    """Cuota del sector de automoción (TIO 2022), demanda de la empresa y reparto final."""
    tio = leer("tio_cpa26").copy()
    tio["cuota_%"] = tio["importado_m_eur"] / tio["importado_m_eur"].sum() * 100
    tio = tio.sort_values("importado_m_eur", ascending=False).reset_index(drop=True)
    es_auto = tio["nace"].astype(str).str.startswith("29")
    cuota = float(tio.loc[es_auto, "cuota_%"].iloc[0])
    puesto = int(tio.index[es_auto][0]) + 1
    demanda_es = leer("prevision_2026")["combinacion"].sum()
    rep = leer("reparto_propuesto")
    return tio, cuota, puesto, demanda_es, rep


def _cabecera_caso(eyebrow, titulo):
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        f"color:#F2994A; margin:0'>{eyebrow}</p>"
        f"<h2 style='margin:0.1rem 0 0.8rem; padding:0'>{titulo}</h2>", unsafe_allow_html=True)


def diapositiva_caso_contexto(alto):
    """Caso de negocio (1 de 3): por qué automoción y qué peso tiene en la electrónica importada."""
    tio, cuota, puesto, demanda_es, rep = _datos_caso()
    foto = imagen("fabrica_coches")
    st.markdown(
        "<p style='font-size:0.85rem; font-weight:600; letter-spacing:0.12em; text-transform:uppercase; "
        "color:#F2994A; margin:0'>Caso de negocio</p>"
        "<div style='display:flex; align-items:center; gap:22px; margin:0.2rem 0 0.8rem'>"
        + (f"<img src='{foto}' style='width:300px; height:150px; object-fit:cover; border-radius:14px; flex:0 0 auto'>"
           if foto else "<div style='font-size:4.8rem'>🚗</div>")
        +         "<div><h2 style='margin:0; padding:0'>Empresa de automoción</h2>"
        "<p style='margin:0.1rem 0 0; font-size:1.35rem; color:#B4530F; font-weight:600'>Previsión de la demanda y "
        "selección de proveedores</p></div></div>", unsafe_allow_html=True)
    izq, der = st.columns([1, 1.25], gap="large")
    tarjeta = ("<div style='background:#ECE9E2; border:1px solid #E2DED4; border-radius:12px; padding:14px 20px; "
               "margin-bottom:12px'><div style='font-weight:700; color:#B4530F; font-size:0.85rem; "
               "letter-spacing:0.05em; text-transform:uppercase'>{t}</div><div style='color:#14213D; "
               "line-height:1.45; margin-top:4px'>{v}</div></div>")
    izq.markdown(
        "<div style='background:#FFFFFF; border-left:6px solid #F2994A; border-radius:12px; padding:14px 20px; "
        "margin-bottom:12px'><div style='font-weight:700; color:#B4530F; font-size:0.85rem; letter-spacing:0.05em; "
        "text-transform:uppercase'>1 · Uno de los sectores más golpeados · Xataka, 13 sep 2021</div>"
        "<div style='font-size:1.25rem; font-weight:700; color:#14213D; line-height:1.35; margin-top:6px'>"
        "<a href='https://www.xataka.com/magnet/21-coches-fabricados-crisis-chips-esta-hundiendo-nuestra-industria-automovilistica' "
        "target='_blank' style='color:#14213D; text-decoration:none'>«…la crisis de los chips está hundiendo nuestra "
        "industria automovilística»</a></div></div>"
        + tarjeta.format(t="2 · Usa los chips para fabricar",
                         v=f"Usa el <b>{cuota:.2f} %</b> de la electrónica importada en España (puesto {puesto} de "
                           f"{len(tio)}, INE, TIO 2022) como componente, no como equipo terminado.")
        + tarjeta.format(t="3 · El caso",
                         v=f"Una <b>empresa ficticia</b> que representa la demanda de todo el sector: el {cuota:.2f} % de "
                           "las importaciones de chips.")
        + "<div style='background:#14213D; color:#F7F6F2; border-radius:12px; padding:16px 20px; line-height:1.5'>"
          "<b style='color:#F2994A'>Objetivo:</b> asegurar los chips de 2026 reduciendo el riesgo de ruptura, "
          "sin disparar el coste.</div>", unsafe_allow_html=True)

    cortos = [("telecomunicaciones", "Telecomunicaciones"), ("programación", "Informática y programación"),
              ("arquitectura", "Ingeniería y arquitectura"), ("deportivos", "Ocio y deporte"),
              ("Productos informáticos", "Fabricación de electrónica"), ("Construcciones", "Construcción"),
              ("reparación e instalación", "Reparación de maquinaria"), ("publicidad", "Publicidad"),
              ("seguridad", "Seguridad"), ("Equipo eléctrico", "Equipo eléctrico"), ("sanitaria", "Sanidad"),
              ("reparación de ordenadores", "Reparación de ordenadores"), ("Vehículos de motor", "Automoción"),
              ("artísticos", "Artes y espectáculos"), ("Maquinaria", "Maquinaria")]

    def corto(nombre):
        for clave, texto in cortos:
            if clave.lower() in nombre.lower():
                return texto
        return nombre if len(nombre) <= 28 else nombre[:26] + "…"

    top = tio.head(15).copy()
    top["sector"] = top["rama_nombre"].map(corto)
    top["grupo"] = np.where(top["nace"].astype(str).str.startswith("29"), "Automoción", "Otros sectores")
    orden = list(top["sector"])[::-1]                 # de mayor (arriba) a menor (abajo)
    top = top.iloc[::-1]
    with der.container(border=True):
        st.markdown("<p style='font-weight:700; font-size:1.1rem; color:#14213D; margin:0'>¿Quién usa la electrónica "
                    "importada? Los 15 primeros sectores (% del total)</p>", unsafe_allow_html=True)
        fig = px.bar(top, x="cuota_%", y="sector", orientation="h", color="grupo",
                     color_discrete_map={"Automoción": NARANJA, "Otros sectores": "#C9C3B5"},
                     text=top["cuota_%"].map("{:.2f} %".format), labels={"cuota_%": "", "sector": "", "grupo": ""})
        fig.update_traces(textposition="outside", cliponaxis=False, textfont_size=11)
        fig.update_layout(height=max(alto - 330, 330), margin=dict(t=10, b=10, l=10, r=40), plot_bgcolor="#FFFFFF",
                          legend=dict(orientation="h", yanchor="bottom", y=1.0, x=1, xanchor="right", font_size=12),
                          showlegend=False)
        fig.update_yaxes(tickfont_size=13, categoryorder="array", categoryarray=orden)
        fig.update_xaxes(showticklabels=False, showgrid=False)
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Fuentes: Xataka (2021); INE, Tabla Input-Output 2022 (CPA 26: toda la electrónica, "
               "no solo chips; aplicarlo a los kg de chips es un supuesto).")


def diapositiva_caso_metodo(alto):
    """Caso de negocio (2 de 3): dashboard del cálculo, de la matriz de partida al coste."""
    import pandas as pd
    import plotly.graph_objects as go
    tio, cuota, puesto, demanda_es, rep = _datos_caso()
    _cabecera_caso("Caso de negocio · Cómo lo resolvemos", "Del análisis de España al plan de la empresa")
    alto_g = max((alto - 360) // 2, 140)
    base = dict(height=alto_g, margin=dict(t=4, b=4, l=4, r=4), plot_bgcolor="#FFFFFF", showlegend=False)
    cfg = {"displayModeBar": False}
    hhi = lambda x: ((x / x.sum() * 100) ** 2).sum()
    nivel = lambda h: "baja" if h < 1500 else "moderada" if h < 1800 else "alta" if h < 2500 else "muy alta"

    def cabecera(paso, titulo, tecnica, cifra, nota):
        st.markdown(
            "<div style='display:flex; justify-content:space-between; align-items:flex-start; gap:8px'>"
            f"<div><span style='background:#F2994A; color:#14213D; font-weight:700; padding:2px 8px; border-radius:6px; "
            f"font-size:0.75rem'>{paso}</span> <b style='color:#14213D'>{titulo}</b>"
            f"<div style='color:#5B6478; font-size:0.8rem; margin-top:2px'>{tecnica}</div></div>"
            f"<div style='text-align:right; white-space:nowrap'><div style='font-size:1.35rem; font-weight:700; "
            f"color:#B4530F; line-height:1.1'>{cifra}</div><div style='color:#5B6478; font-size:0.75rem'>{nota}</div></div></div>",
            unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3, gap="small")
    c4, c5, c6 = st.columns(3, gap="small")

    # 1 · Punto de partida: la matriz ABC-XYZ de P3
    prov = leer("proveedores_puntuados")
    candidatas = {"AX", "AY", "AZ", "BX", "BY", "BZ", "CX", "CY"}
    celdas = "<div></div>" + "".join(f"<div style='text-align:center; font-weight:700; color:#14213D'>{x}</div>" for x in "XYZ")
    for a in "ABC":
        celdas += f"<div style='font-weight:700; color:#14213D; display:flex; align-items:center'>{a}</div>"
        for x in "XYZ":
            n = int(((prov["clase_abc"] == a) & (prov["clase_xyz"] == x)).sum())
            si = (a + x) in candidatas and n > 0
            celdas += (f"<div style='border-radius:6px; text-align:center; padding:4px 0; font-weight:700; "
                       f"background:{'#FCEBDD' if si else '#EEECE6'}; border:2px solid {'#F2994A' if si else 'transparent'}; "
                       f"color:{'#14213D' if si else '#9AA5B8'}'>{n}</div>")
    with c1.container(border=True):
        cabecera("P3", "Punto de partida", "Matriz ABC-XYZ de proveedores (ya calculada)",
                 f"{int(prov['candidato'].sum())} candidatos", "A + B + C estables")
        st.markdown(f"<div style='display:grid; grid-template-columns:24px repeat(3, 1fr); gap:6px; height:{alto_g}px; "
                    f"align-content:center'>{celdas}</div>", unsafe_allow_html=True)

    # 2 · Los modelos (P2): previsión de España para 2026
    d = leer("prevision_2026")
    y = d[d["fecha"].dt.year == 2026]
    modelos = [("Seasonal naive", "seasonal_naive", "#C9C3B5"), ("Holt-Winters", "holt_winters", "#9AA5B8"),
               ("XGBoost", "xgboost", "#3D5A80"), ("Combinación", "combinacion", NARANJA)]
    tot = [y[col].sum() / 1e6 for _, col, _ in modelos]
    with c2.container(border=True):
        cabecera("P2", "Los modelos", "Previsión de España para 2026 (millones de kg)", f"{tot[-1]:,.2f} M kg",
                 "combinación = media de los tres")
        fig = go.Figure(go.Bar(y=[m for m, _, _ in modelos], x=tot, orientation="h", marker_color=[c for *_, c in modelos],
                               text=[f"{t:,.2f}" for t in tot], textposition="outside", cliponaxis=False))
        fig.update_layout(**base)
        fig.update_xaxes(visible=False, range=[0, max(tot) * 1.25])
        fig.update_yaxes(tickfont_size=11, autorange="reversed")
        st.plotly_chart(fig, width="stretch", config=cfg)

    # 3 · Kg a repartir: previsión × cuota del sector
    p26 = y.copy()
    p26["kg"] = p26["combinacion"] * cuota / 100
    meses = ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    with c3.container(border=True):
        cabecera("Cálculo", "Kg a repartir", f"{tot[-1]:,.2f} M kg × {cuota:.2f} % (cuota del sector)",
                 f"{p26['kg'].sum():,.0f} kg", f"{p26['kg'].sum() / 12 / 1e3:,.2f} t al mes")
        fig = go.Figure(go.Bar(x=[meses[m - 1] + str(i) for i, m in enumerate(p26["fecha"].dt.month)], y=p26["kg"] / 1e3,
                               marker_color=NARANJA, text=(p26["kg"] / 1e3).map("{:.0f}".format), textposition="outside",
                               cliponaxis=False))
        fig.update_layout(**base)
        fig.update_xaxes(tickvals=[meses[m - 1] + str(i) for i, m in enumerate(p26["fecha"].dt.month)],
                         ticktext=[meses[m - 1] for m in p26["fecha"].dt.month], tickfont_size=10)
        fig.update_yaxes(visible=False, range=[0, p26["kg"].max() / 1e3 * 1.3])
        st.plotly_chart(fig, width="stretch", config=cfg)

    # 4 · HHI de las compras de la empresa (kg)
    h_hoy, h_prop = hhi(rep["kg_actual"]), hhi(rep["kg_final"])
    asia = rep["region"] == "Asia"
    with c4.container(border=True):
        cabecera("P1", "Concentración (HHI)", "Suma de las cuotas² de los países (kg)", f"{h_prop:,.2f}",
                 f"{nivel(h_prop)} · hoy {h_hoy:,.2f} ({nivel(h_hoy)})")
        fig = go.Figure(go.Bar(y=["Hoy", "Propuesta"], x=[h_hoy, h_prop], orientation="h",
                               marker_color=["#C9C3B5", NARANJA], text=[f"{h_hoy:,.2f}", f"{h_prop:,.2f}"],
                               textposition="outside", cliponaxis=False))
        for u in (1500, 1800, 2500):
            fig.add_vline(x=u, line_dash="dot", line_color="#9AA5B8")
        fig.update_layout(**base)
        fig.update_xaxes(visible=False, range=[0, max(h_hoy, 2500) * 1.25])
        fig.update_yaxes(tickfont_size=12, autorange="reversed")
        st.plotly_chart(fig, width="stretch", config=cfg)
        st.caption(f"Líneas: 1,500 · 1,800 · 2,500. Asia: {rep.loc[asia, 'kg_actual'].sum() / rep['kg_actual'].sum() * 100:.2f} % "
                   f"→ {rep.loc[asia, 'kg_final'].sum() / rep['kg_final'].sum() * 100:.2f} % de los kg.")

    # 5 · CR3 de las compras de la empresa (kg)
    def cr3(col):
        cu = rep[col] / rep[col].sum() * 100
        top = cu.nlargest(3)
        return top.sum(), ", ".join(rep.loc[top.index, "pais"])
    cr_hoy, p_hoy = cr3("kg_actual")
    cr_prop, p_prop = cr3("kg_final")
    with c5.container(border=True):
        cabecera("P1", "Concentración (CR3)", "Cuota de los 3 primeros países (kg)", f"{cr_prop:.2f} %",
                 f"hoy {cr_hoy:.2f} %")
        fig = go.Figure(go.Bar(y=["Hoy", "Propuesta"], x=[cr_hoy, cr_prop], orientation="h",
                               marker_color=["#C9C3B5", NARANJA], text=[f"{cr_hoy:.2f} %", f"{cr_prop:.2f} %"],
                               textposition="outside", cliponaxis=False))
        fig.update_layout(**base)
        fig.update_xaxes(visible=False, range=[0, 100])
        fig.update_yaxes(tickfont_size=12, autorange="reversed")
        st.plotly_chart(fig, width="stretch", config=cfg)
        st.caption(f"Hoy: {p_hoy}. Propuesta: {p_prop}.")

    # 6 · Coste anual de la empresa
    hoy = rep["coste_actual_eur"].sum() * cuota / 100 / 1e6
    prop = rep["coste_final_eur"].sum() * cuota / 100 / 1e6
    with c6.container(border=True):
        cabecera("€", "Coste anual", "kg × €/kg mediano de cada país", f"+{(prop / hoy - 1) * 100:.2f} %",
                 f"+{prop - hoy:,.2f} M€ al año")
        fig = go.Figure(go.Bar(y=["Como hoy", "Diversificado"], x=[hoy, prop], orientation="h",
                               marker_color=["#C9C3B5", NARANJA], text=[f"{hoy:,.2f} M€", f"{prop:,.2f} M€"],
                               textposition="outside", cliponaxis=False))
        fig.update_layout(**base)
        fig.update_xaxes(visible=False, range=[0, prop * 1.3])
        fig.update_yaxes(tickfont_size=12, autorange="reversed")
        st.plotly_chart(fig, width="stretch", config=cfg)
        st.caption("Diversificar cuesta más, a cambio de menos riesgo.")


def diapositiva_caso_plan(alto):
    """Caso de negocio (3 de 3): el plan de compras mensual por país, el coste y la recomendación."""
    tio, cuota, puesto, demanda_es, rep = _datos_caso()
    f = rep[rep["kg_final"] > 0].copy()
    f["kg_mes"] = f["kg_final"] * cuota / 100 / 12
    kg = demanda_es * cuota / 100
    coste = f["coste_final_eur"].sum() * cuota / 100
    sobre = (f["coste_final_eur"].sum() - f["coste_actual_eur"].sum()) * cuota / 100
    pct = (f["coste_final_eur"].sum() / f["coste_actual_eur"].sum() - 1) * 100
    _cabecera_caso("Caso de negocio · El plan de compras", "A quién comprar y cuánto, cada mes")
    izq, der = st.columns([1, 2], gap="large")
    tarjeta = ("<div style='background:#ECE9E2; border:1px solid #E2DED4; border-radius:12px; padding:12px 18px; "
               "margin-bottom:10px'><div style='color:#3D4A63'>{t}</div>"
               "<div style='font-size:1.9rem; font-weight:700; color:{c}; line-height:1.2'>{v}</div>"
               "<div style='color:#3D4A63; font-size:0.88rem'>{n}</div></div>")
    izq.markdown(
        tarjeta.format(t="Kg que necesita en 2026", v=f"{kg:,.0f} kg", c="#B4530F", n=f"{kg / 12 / 1e3:,.2f} t al mes")
        + tarjeta.format(t="Coste anual del plan", v=f"{coste / 1e6:,.2f} M€", c="#14213D",
                         n=f"diversificar: +{sobre / 1e6:,.2f} M€ (+{pct:.2f} %)")
        + "<div style='background:#14213D; color:#F7F6F2; border-radius:12px; padding:14px 18px; line-height:1.5'>"
          "<b style='color:#F2994A'>Recomendación:</b><br>· Comprar a 24 países: ninguno por encima del 40 % y Asia ≤ 15 %.<br>"
          "· Añadir <b style='color:#F2994A'>stock de seguridad</b>: la previsión se quedó un 14.25 % corta.<br>"
          "· Revisar el plan cada mes con los datos nuevos.</div>", unsafe_allow_html=True)
    top = f.sort_values("kg_mes", ascending=False).head(12).iloc[::-1]
    with der.container(border=True):
        st.markdown("<p style='font-weight:700; font-size:1.1rem; color:#14213D; margin:0'>Kg al mes por país (los 12 "
                    "primeros de 24)</p>", unsafe_allow_html=True)
        fig = px.bar(top, x="kg_mes", y="pais", orientation="h", color="region", color_discrete_map=COLORES_REGION,
                     text=top["kg_mes"].map("{:,.0f}".format), labels={"kg_mes": "Kg al mes", "pais": "", "region": ""})
        fig.update_traces(textposition="outside", cliponaxis=False, textfont_size=12)
        fig.update_layout(height=max(alto - 200, 380), margin=dict(t=10, b=10, l=10, r=50), plot_bgcolor="#FFFFFF",
                          legend=dict(orientation="h", yanchor="bottom", y=1.0, x=1, xanchor="right", font_size=12),
                          yaxis=dict(categoryorder="array", categoryarray=list(top["pais"])))
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Propuesta final del reparto (tope del 40 % por país y Asia ≤ 15 %) × cuota del sector de automoción. "
               "Coste: kg × €/kg mediano de cada país (2023–2025).")


# ---------------------------------------------------------------------------
# Página
# ---------------------------------------------------------------------------
PLANTILLA = """<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&family=Inter:wght@400;600&display=swap">
<style>
html, body { margin: 0; height: 100%; background: transparent; overflow: hidden; }
p, h1, h2, h3, ul { margin: 0; }
#stage { position: absolute; top: 0; left: 0; width: 1920px; height: 1080px; transform-origin: top left; }
section { position: relative; width: 1920px; height: 1080px; overflow: hidden; }
__CSS__
</style></head><body>
<div id="stage">__SLIDE__</div>
<script>
function ajustar() {
  const escala = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);   // cabe entera: ni más ancha ni más alta que el hueco
  const stage = document.getElementById('stage');
  stage.style.transform = 'scale(' + escala + ')';
  stage.style.left = ((window.innerWidth - 1920 * escala) / 2) + 'px';
}
window.addEventListener('resize', ajustar);
ajustar();
document.querySelectorAll('a').forEach(a => { a.target = '_blank'; a.rel = 'noopener'; });
</script></body></html>"""

# Presentación principal (1-21) o anexo de la previsión (22-26): la página «Anexo» ejecuta este mismo archivo con MODO_ANEXO = True
MODO_ANEXO = globals().get("MODO_ANEXO", False)
N_PRINCIPAL = 24
INICIO = N_PRINCIPAL if MODO_ANEXO else 0
LISTA = DIAPOSITIVAS[N_PRINCIPAL:] if MODO_ANEXO else DIAPOSITIVAS[:N_PRINCIPAL]
CLAVE = "diapo_anexo" if MODO_ANEXO else "diapo"

if CLAVE not in st.session_state:
    st.session_state[CLAVE] = 0

n = len(LISTA)
# Si venías de una versión con más diapositivas, el número guardado puede quedar fuera de rango
st.session_state[CLAVE] = min(max(st.session_state[CLAVE], 0), n - 1)

with st.sidebar:
    alto = st.slider("Alto de la diapositiva (px)", 400, 1080, 600, 20, key=f"alto_{CLAVE}")

col_ant, col_sel, col_sig = st.columns([1, 4, 1])
with col_ant:
    if st.button("◀ Anterior", use_container_width=True, disabled=st.session_state[CLAVE] == 0):
        st.session_state[CLAVE] -= 1
        st.rerun()
with col_sig:
    if st.button("Siguiente ▶", use_container_width=True, disabled=st.session_state[CLAVE] == n - 1):
        st.session_state[CLAVE] += 1
        st.rerun()
with col_sel:
    elegida = st.selectbox(
        "Diapositiva", range(n), index=st.session_state[CLAVE],
        format_func=lambda i: LISTA[i]["titulo"], label_visibility="collapsed",
    )
    if elegida != st.session_state[CLAVE]:
        st.session_state[CLAVE] = elegida
        st.rerun()

actual = LISTA[st.session_state[CLAVE]]
if actual.get("grafico") == "chips":  # diapositiva con gráfico de datos
    diapositiva_chips(alto)
elif actual.get("grafico") == "p1":
    diapositiva_p1(alto)
elif actual.get("grafico") == "p1_asia":
    diapositiva_p1_asia(alto)
elif actual.get("grafico") == "p1_abc":
    diapositiva_p1_abc(alto)
elif actual.get("grafico") == "p2":
    diapositiva_p2(alto)
elif actual.get("grafico") == "mediana":
    diapositiva_mediana(alto)
elif actual.get("grafico") == "eda":
    diapositiva_eda(alto, 1)
elif actual.get("grafico") == "eda_anual":
    diapositiva_eda(alto, 3)
elif actual.get("grafico") == "eda_origen":
    diapositiva_eda(alto, 2)
elif actual.get("grafico") == "p2_datos":
    diapositiva_p2_datos(alto)
elif actual.get("grafico") == "xyz":
    diapositiva_xyz(alto, 1)
elif actual.get("grafico") == "xyz_graf":
    diapositiva_xyz(alto, 2)
elif actual.get("grafico") == "dilema":
    diapositiva_dilema(alto)
elif actual.get("grafico") == "p3":
    diapositiva_p3(alto)
elif actual.get("grafico") == "p3_a":
    diapositiva_p3_a(alto)
elif actual.get("grafico") == "caso_contexto":
    diapositiva_caso_contexto(alto)
elif actual.get("grafico") == "caso_metodo":
    diapositiva_caso_metodo(alto)
elif actual.get("grafico") == "caso_plan":
    diapositiva_caso_plan(alto)
elif actual.get("grafico") == "p3_b":
    diapositiva_p3_b(alto)
else:
    pagina = PLANTILLA.replace("__CSS__", CSS).replace("__SLIDE__", actual["html"])
    if hasattr(st, "iframe"):  # versiones recientes de Streamlit
        st.iframe(pagina, height=alto)   # mismo alto que las diapositivas con gráficos
    else:  # versiones anteriores
        components.html(pagina, height=alto)

MOSTRAR_NOTAS = False   # True para volver a ver las notas del orador · guion
if MOSTRAR_NOTAS:
    with st.expander("Notas del orador · guion"):
        i = INICIO + st.session_state[CLAVE] + 1
        if i in GUION:
            tiempo, bloque, texto = GUION[i]
            if MODO_ANEXO:
                st.markdown(f"**⏱ {tiempo}** · {bloque} · solo si hay tiempo o si preguntan")
            else:
                hasta = sum(int(t.split(":")[0]) * 60 + int(t.split(":")[1]) for t, _, _ in (GUION[k] for k in GUION if k <= i))
                st.markdown(f"**⏱ {tiempo}** · bloque {bloque} · al acabar esta diapositiva vas por el **minuto "
                            f"{hasta // 60}:{hasta % 60:02d}** (objetivo: unos 15:10 con el cierre)")
            st.markdown(texto)
        # Las notas técnicas («si preguntan») están en el resumen de estudio del proyecto, no en la presentación

if st.session_state[CLAVE] == n - 1:
    destino = ("pages/5_Gracias.py", "Ir a Gracias") if MODO_ANEXO else ("Resumen.py", "Ir a Conclusiones")
    st.markdown(f"**Siguiente:** {'gracias' if MODO_ANEXO else 'las conclusiones'}.")
    try:
        st.page_link(destino[0], label=destino[1], icon="➡️")
    except Exception:
        st.caption("Usa el menú de la izquierda.")
