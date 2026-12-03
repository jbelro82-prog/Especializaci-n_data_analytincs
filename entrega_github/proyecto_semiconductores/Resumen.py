"""Cierre: conclusiones, limitaciones y líneas futuras."""
import streamlit as st

st.set_page_config(page_title="Conclusiones", page_icon="🔷", layout="wide")

st.markdown("""
<style>
.cierre-texto { max-width:1100px; }
.cierre-texto h2 { color:#14213D; border-bottom:3px solid #F2994A; padding-bottom:0.5rem; margin:1.8rem 0 0.8rem; font-size:1.6rem; }
.cierre-texto ul { padding-left:1.4rem; margin:0; }
.cierre-texto li { font-size:1.05rem; line-height:1.55; margin-bottom:0.5rem; color:#2A3550; padding-left:0.3rem; }
.cierre-texto li::marker { color:#F2994A; }
</style>
""", unsafe_allow_html=True)

st.title("Conclusiones")

st.markdown("""
<div class="cierre-texto" style="margin-top:0.5rem">

<ul>
<li><b>Dependencia:</b> no dependemos de un país, sino de Asia, que ha ganado peso desde la crisis.</li>
<li><b>Proveedores:</b> hay alternativas fiables fuera de Asia, pero son pequeñas: diversificar concentra más en Alemania y tiene un coste.</li>
</ul>

<h2>Limitaciones</h2>
<ul>
<li>Medimos en kg porque contar piezas es muy complejo: un chip pesa muy poco.</li>
<li>Lo que llega de Europa, sobre todo de Alemania, podrían ser reexpediciones de chips asiáticos.</li>
<li>El reparto trata todos los chips como intercambiables, aunque cada país vende tipos distintos: es una propuesta orientativa.</li>
</ul>

<h2>Líneas futuras</h2>
<ul>
<li>Prever la demanda (Holt-Winters y XGBoost) con variables explicativas, como el plan de producción, para calcular el stock de seguridad.</li>
<li>Medir el riesgo por país y por tipo de chip.</li>
<li>Aplicarlo a una empresa real con los datos de su ERP y actualizarlo cada mes.</li>
</ul>

</div>
""", unsafe_allow_html=True)

MOSTRAR_NOTAS = False   # True para volver a ver las notas del orador · guion
if MOSTRAR_NOTAS:
    with st.expander("Notas del orador · guion"):
        st.markdown(
            "**⏱ 0:50** · Cierre · al acabar vas por el **minuto 15:10**\n\n"
            "Recapitulemos. **P1:** no dependemos de un país, sino de Asia, que gana peso. **P2:** hay alternativas "
            "fuera de Asia, pero son pequeñas: diversificar concentra más en Alemania y tiene un coste, que es un seguro.\n\n"
            "Con sus **limitaciones**: el kg es aproximado, parte de lo que llega de Alemania pueden ser reexpediciones "
            "y el reparto trata todos los chips como iguales. Y como **líneas futuras**: prever la demanda con variables "
            "explicativas para calcular el stock de seguridad, el riesgo por país y por tipo de chip, y aplicarlo con los "
            "datos reales de una empresa.\n\n"
            "Vuelvo a la frase del principio: **cuando falla un proveedor, se para la cadena**. Con datos podemos ver "
            "el riesgo antes de que llegue.")

st.page_link("pages/6_Anexo_prevision.py", label="Anexo · Línea futura: previsión de la demanda", icon="📎")
st.page_link("pages/5_Gracias.py", label="Ir a Gracias", icon="➡️")
