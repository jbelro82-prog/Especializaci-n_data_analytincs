"""Anexo: la previsión de la demanda (línea futura). Muestra las diapositivas A1-A5 de la presentación."""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parent / "0_Presentacion.py"), init_globals={"MODO_ANEXO": True},
               run_name="__main__")
