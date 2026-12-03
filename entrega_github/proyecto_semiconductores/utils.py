"""Funciones comunes del dashboard: lectura de las tablas del modelo de datos e indicadores."""
from pathlib import Path

import pandas as pd
import streamlit as st

PROC = Path(__file__).parent / "datos" / "procesados"
FIN = "2025-12-01"                       # periodo común del análisis: años completos 2015-2025

CODIGOS = {"id_pais": str, "partner": str, "codigo": str, "familia": str, "partida": str,
           "rama_codigo": str, "nace": str}
# Paleta de la presentación (la misma que .streamlit/config.toml)
AZUL = "#14213D"          # azul marino: lo principal y la UE
NARANJA = "#F2994A"       # naranja: lo que se quiere destacar y Asia (el riesgo)
NARANJA_OSCURO = "#B4530F"
GRIS_AZUL = "#9AA5B8"     # secundario
ARENA = "#C9C3B5"         # situación de referencia
AZUL_MEDIO = "#3D5A80"
COLORES_REGION = {"UE": AZUL, "Asia": NARANJA, "resto": GRIS_AZUL}

# Comext da los socios con código ISO de dos letras y nombre largo en inglés: nombres cortos en español
# para los principales; el resto, el nombre en inglés sin las notas entre paréntesis.
NOMBRES_ES = {"DE": "Alemania", "NL": "Países Bajos", "JP": "Japón", "CN": "China", "FR": "Francia",
              "CZ": "República Checa", "US": "Estados Unidos", "GB": "Reino Unido", "BE": "Bélgica",
              "IT": "Italia", "TW": "Taiwán", "PT": "Portugal", "MY": "Malasia", "HU": "Hungría",
              "TH": "Tailandia", "KR": "Corea del Sur", "SG": "Singapur", "PH": "Filipinas", "CH": "Suiza",
              "AT": "Austria", "IE": "Irlanda", "PL": "Polonia", "IL": "Israel", "VN": "Vietnam",
              "HK": "Hong Kong", "IN": "India", "SE": "Suecia", "MX": "México", "MA": "Marruecos"}
# Mismos países que la región «Asia» de dim_pais_origen (Datacomex), con su código ISO
ASIA_ISO = {"LB", "SY", "IQ", "IR", "IL", "PS", "TL", "JO", "SA", "KW", "BH", "QA", "AE", "OM", "YE", "AF",
            "PK", "IN", "BD", "MV", "LK", "NP", "BT", "MM", "TH", "LA", "VN", "KH", "ID", "MY", "BN", "SG",
            "PH", "CN", "KP", "KR", "JP", "TW", "HK", "MO"}


@st.cache_data
def leer(nombre):
    """Lee una tabla de datos/procesados: códigos como texto y solo lo vacío como NaN ("NA" = Namibia)."""
    ruta = PROC / f"{nombre}.csv"
    columnas = pd.read_csv(ruta, nrows=0).columns
    return pd.read_csv(ruta, dtype=CODIGOS, keep_default_na=False, na_values=[""],
                       parse_dates=["fecha"] if "fecha" in columnas else False)


@st.cache_data
def origen_chips():
    """Importaciones de chips por país de ORIGEN (Datacomex): países reales, 2015-2025."""
    d = (leer("hechos_origen")
         .merge(leer("dim_producto")[["codigo", "bloque"]], on="codigo")
         .merge(leer("dim_pais_origen")[["id_pais", "pais", "tipo_socio", "ue", "region"]], on="id_pais"))
    d = d[(d["bloque"] == "chips") & (d["tipo_socio"] == "país") & (d["fecha"] <= FIN)].copy()
    d["anio"] = d["fecha"].dt.year
    return d


@st.cache_data
def expedicion_chips():
    """Importaciones de chips por país de EXPEDICIÓN (Comext): socios reales, 2015-2025."""
    d = (leer("hechos_expedicion_es")
         .merge(leer("dim_producto")[["codigo", "bloque"]], on="codigo")
         .merge(leer("dim_socio_comext")[["partner", "nombre", "tipo_socio", "ue"]], on="partner"))
    d = d[(d["bloque"] == "chips") & (d["tipo_socio"] != "no especificado") & (d["fecha"] <= FIN)].copy()
    d["anio"] = d["fecha"].dt.year
    corto = d["nombre"].str.split(" (", regex=False).str[0]
    d["pais_es"] = d["partner"].map(NOMBRES_ES).fillna(corto)             # solo para mostrar
    d["region"] = "resto"
    d.loc[d["partner"].isin(ASIA_ISO), "region"] = "Asia"
    d.loc[d["ue"] == "UE", "region"] = "UE"
    return d.rename(columns={"nombre": "pais"})


def indicadores(d):
    """HHI, CR3 y número equivalente de proveedores a partir del valor (€) por país."""
    cuotas = d.groupby("pais")["valor_eur"].sum()
    cuotas = cuotas / cuotas.sum() * 100
    hhi = (cuotas ** 2).sum()
    return {"hhi": hhi, "cr3": cuotas.nlargest(3).sum(), "n_equivalente": 10_000 / hhi}


def nivel_hhi(hhi):
    """Escala de cuatro niveles (guías de EE. UU. de 2010 y 2023)."""
    if hhi < 1_500:
        return "baja"
    if hhi < 1_800:
        return "moderada"
    if hhi < 2_500:
        return "alta"
    return "muy alta"


def fmt(x, decimales=2):
    """Formato inglés: coma para los miles y punto para los decimales."""
    return f"{x:,.{decimales}f}"