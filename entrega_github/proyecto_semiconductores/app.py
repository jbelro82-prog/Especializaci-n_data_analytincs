"""Menú de la app: aquí se decide a mano el orden, el nombre y las secciones de las páginas.

Se arranca con:  python3 -m streamlit run app.py

Para cambiar el orden, mueve las líneas de st.Page dentro de MENU.
La primera página con default=True es la que se abre al entrar.
"""
import streamlit as st

MENU = {
    "Historia": [
        st.Page("pages/0_Presentacion.py", title="Presentación", icon="📖", default=True),
    ],
    "Cierre": [
        st.Page("Resumen.py", title="Conclusiones", icon="✅"),
    ],
    "Anexo · Línea futura": [
        st.Page("pages/6_Anexo_prevision.py", title="Previsión de la demanda", icon="📎"),
    ],
    "Final": [
        st.Page("pages/5_Gracias.py", title="Gracias", icon="💬"),
    ],
}

st.navigation(MENU).run()
