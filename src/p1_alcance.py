# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py

PROYECTO = {
    "nombre": "Keep Mind - IA · Asistente de solicitudes de cambio de ingeniería",

    "situacion": "En el seguimiento de lanzamientos de vehículos, el Project Manager (PM) recibe solicitudes de cambio de ingeniería en texto libre (calibración de frenos, proveedor de celdas de batería, software de la ECU) y las analiza a mano con una matriz de impacto y el cronograma.",
    "brecha":    "El análisis depende de la memoria y del tiempo de una sola persona: no hay un registro uniforme de qué se aprobó y a quién se avisó, y es fácil olvidar un área afectada.",
    "impacto":   "Un área que no se entera a tiempo descubre el cambio tarde, hay que repetir pruebas o herramentales y se mueven hitos del lanzamiento. Como referencia externa, un análisis de impacto toma entre 30 min y 2 h por solicitud (Borg et al., arXiv:1605.07105).",
    "necesidad": "Un primer análisis rápido y uniforme que el PM revise y apruebe, que deje rastro y que no escriba nada oficial sin aprobación humana.",

    "tareas": [
        ("Dado el componente y la descripción de un cambio, identifica las áreas afectadas en la matriz de impacto, o responde SIN COINCIDENCIA si el componente no está", False, ""),
        ("Consulta los hitos relacionados (fecha plan, avance y estatus) y propone un riesgo con probabilidad e impacto enteros de 1 a 5", False, ""),
        ("Registra el cambio en Supabase (change_requests) solo después de la aprobación del PM", True,
         "Crea un registro oficial que otras personas consultan y no se deshace solo; si el análisis es incorrecto, las áreas planean sobre un cambio mal evaluado."),
    ],

    "no_hace": [
        "No aprueba ni rechaza cambios por su cuenta.",
        "No libera diseños ni modifica presupuesto o alcance.",
        "No escribe en Supabase sin aprobación humana y no envía correos.",
        "No responde temas ajenos al proyecto ni usa datos personales.",
        "No inventa áreas, hitos ni fechas: si un servicio no responde, lo dice.",
    ],

    "requisitos_funcionales": [
        "Pedir aclaración con una sola pregunta si falta el componente o la descripción del cambio.",
        "Identificar las áreas afectadas desde la matriz de impacto, o responder SIN COINCIDENCIA.",
        "Consultar los hitos relacionados en Supabase (fecha plan, avance y estatus).",
        "Proponer un riesgo con probabilidad e impacto enteros de 1 a 5.",
        "Registrar el cambio en Supabase solo después de la aprobación del PM.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 30 s con Gemini gratuito (meta que se medirá en las pruebas).",
        "Recordar las preferencias del PM aunque el programa se reinicie.",
        "Seguridad: ninguna llave en el código, solo datos sintéticos y como máximo un registro en Supabase por solicitud.",
    ],
}

# Se cambia en la Fase 7, cuando exista el repositorio.
ENLACE_REPO = "https://github.com/JaviM156/keep-mind-ia-proyecto-4-4"
