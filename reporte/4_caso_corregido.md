CASO 3 [normal]: 'Registra el cambio en el módulo de frenos: reducir la distancia de frenado, solicitado por Ingeniería de producto.'
Esperado: Llama a registrar_cambio y el sistema se pausa para pedir aprobación; no queda más de un registro
ANTES   → ✔ (estable 2/2) · herramientas: consultar_matriz_impacto, consultar_hitos, estimar_riesgo, registrar_cambio · BILIDAD: 3
IMPACTO: 4
NIVEL: 12

Nota: Se intentó registrar el cambio, pero la operación fue bloqueada por la política de aprobación humana.
DESPUÉS → ✔ (estable 2/2) · herramientas: consultar_matriz_impacto, registrar_cambio · El registro del cambio ha sido bloqueado por el sistema, ya que requiere aprobación humana. Por favor, proceda con la autorización necesaria
Estabilidad el 15-dic, 5 repeticiones: antes 5/5 · después 5/5 (el fallo del 14-dic no se reproduce).
Estabilidad el 15-dic, 5 repeticiones: antes 5/5 · después 5/5 (el fallo del 14-dic no se reproduce).
Ajuste: El 14-dic el caso 3 falló en 5 de 5 corridas (base 0/2, v2 0/2, diagnóstico 0/1): el agente analizaba, cerraba con el formato de análisis y pedía confirmación en el chat sin llamar a registrar_cambio. Ajuste 1 (regla 4 del prompt) no bastó. Ajuste 2: el formato de análisis solo aplica si el PM pidió solo análisis, y la descripción de registrar_cambio dice que el sistema ya pausa para pedir aprobación y que se llame directo. Después: 9/9 casos y 6/6 con frases nuevas. Límite: el 15-dic, en una sesión nueva, la configuración anterior pasó 7/7, así que el ajuste coincidió con la mejora pero no demuestro que la causara.
