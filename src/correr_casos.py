"""Corre los 9 casos de prueba contra el modelo real:  python src/correr_casos.py"""
import os, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from dotenv import load_dotenv
load_dotenv(AQUI.parent / ".env")
if not os.environ.get("GEMINI_API_KEY"):
    sys.exit("Falta GEMINI_API_KEY: copia env_example a .env y pega TU llave de Gemini.")
os.environ["REGISTRO_REAL"] = "0"          # las pruebas nunca escriben en la base de datos

import motor, mesa
import p2_diseno as p2, p3_herramientas as p3, p4_casos as p4, p5_controles as p5

agente = motor.construir_agente(p3.HERRAMIENTAS, p3.TIER, p2.PROMPT, max_mensajes=p2.MAX_MENSAJES,
                                decidir=p5.decidir, redactar=p5.redactar, filtro_entrada=p5.filtro_entrada)
filas = motor.correr_casos(agente, p4.CASOS, decision_auto="rechazar", reiniciar=mesa.reiniciar,
                           repeticiones=p4.REPETICIONES, etiqueta="repo")
motor.mostrar_corrida(filas)
