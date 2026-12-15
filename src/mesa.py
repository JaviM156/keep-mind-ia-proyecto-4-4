"""Datos SINTÉTICOS de Keep Mind - IA (solicitudes de cambio de ingeniería).

Nada aquí es real: las solicitudes y la matriz de impacto son inventadas (origen: hoja KeepMind_3_4_Datos_Sinteticos
de la Actividad 3.4). Los hitos NO están aquí: viven en Supabase y se consultan por API (Fase 2).
Las herramientas se agregan en la Fase 2; por ahora este archivo solo trae datos.
"""
import copy

SOLICITUDES_INICIALES = [
    {"id": "SC-001", "fecha": "2026-11-02", "componente": "Módulo de frenos", "area_solicitante": "Ingeniería de producto",
     "descripcion": "Cambio de calibración del módulo para reducir la distancia de frenado en prueba a baja temperatura.", "estatus": "Pendiente"},
    {"id": "SC-002", "fecha": "2026-11-03", "componente": "Celdas de batería", "area_solicitante": "Compras",
     "descripcion": "Cambio de proveedor de celdas por retraso en la entrega del proveedor actual.", "estatus": "Pendiente"},
    {"id": "SC-003", "fecha": "2026-11-04", "componente": "Software ECU", "area_solicitante": "Electrónica",
     "descripcion": "Actualización de software para corregir un mensaje de error intermitente en el tablero.", "estatus": "Pendiente"},
    {"id": "SC-004", "fecha": "2026-11-05", "componente": "Chasis (travesaño delantero)", "area_solicitante": "Ingeniería de producto",
     "descripcion": "Refuerzo del travesaño por resultados de la prueba de resistencia estructural.", "estatus": "Pendiente"},
    {"id": "SC-005", "fecha": "2026-11-06", "componente": "Módulo de infoentretenimiento", "area_solicitante": "Electrónica",
     "descripcion": "Sustitución del procesador por escasez de semiconductores.", "estatus": "Pendiente"},
    {"id": "SC-006", "fecha": "2026-11-09", "componente": "Faro delantero", "area_solicitante": "Regulatorio",
     "descripcion": "Cambio de lente para mejorar el patrón de luz en la homologación.", "estatus": "Pendiente"},
    {"id": "SC-007", "fecha": "2026-11-10", "componente": "Suspensión trasera", "area_solicitante": "Ingeniería de producto",
     "descripcion": "Ajuste del amortiguador para mejorar el confort sin cambiar el soporte.", "estatus": "Pendiente"},
    {"id": "SC-008", "fecha": "2026-11-11", "componente": "Bomba de combustible", "area_solicitante": "Calidad",
     "descripcion": "Nuevo conector por falla de sellado detectada en piloto de manufactura.", "estatus": "Pendiente"},
]

# Matriz de impacto (17 filas, 8 componentes clave): qué áreas y actividades afecta cada componente.
def _f(clave, area, actividad, prioridad, aprob):
    return {"componente_clave": clave, "area": area, "actividad": actividad, "prioridad": prioridad, "requiere_aprobacion": aprob}

MATRIZ_IMPACTO = [
    _f("freno", "Seguridad vial", "Revalidación de pruebas de frenado y NCAP", "Alta", True),
    _f("freno", "Calidad", "Actualización de PFMEA y Plan de Control", "Media", True),
    _f("freno", "Manufactura", "Revisión de instrucciones de trabajo", "Media", True),
    _f("bateria", "Compras", "Notificación a proveedores y PPAP del nuevo proveedor", "Alta", True),
    _f("bateria", "Seguridad vial", "Pruebas de seguridad eléctrica", "Alta", True),
    _f("ecu", "Electrónica", "Re-congelamiento de software y pruebas de regresión", "Alta", True),
    _f("ecu", "Calidad", "Validación de software en banco", "Media", True),
    _f("chasis", "Seguridad vial", "Repetición de pruebas de choque", "Alta", True),
    _f("chasis", "Manufactura", "Revisión de herramentales y soldadura", "Media", True),
    _f("infoentretenimiento", "Compras", "Cotización y PPAP del procesador alterno", "Media", True),
    _f("infoentretenimiento", "Electrónica", "Compatibilidad de software", "Media", True),
    _f("faro", "Regulatorio", "Reproceso de homologación de iluminación", "Alta", True),
    _f("faro", "Calidad", "Inspección de lote de lentes", "Baja", False),
    _f("suspension", "Calidad", "Actualización de Plan de Control", "Baja", False),
    _f("suspension", "Manufactura", "Revisión de instrucciones de trabajo", "Baja", False),
    _f("combustible", "Calidad", "Análisis de falla y 8D", "Alta", True),
    _f("combustible", "Compras", "Notificación al proveedor del conector", "Media", True),
]

# ── Estado de trabajo (se reinicia antes de cada caso de prueba)
SOLICITUDES, SALIDA = [], []      # SALIDA: registros de cambio hechos en la corrida (para las pruebas)
CLIENTES = {}                     # lo usan los guardrails de las Fases 5 y 6: lo definimos entonces

def reiniciar():
    """Deja los datos como al inicio."""
    SOLICITUDES.clear(); SOLICITUDES.extend(copy.deepcopy(SOLICITUDES_INICIALES))
    SALIDA.clear()

# Se llenan en la Fase 2, cuando escribamos las herramientas.
HERRAMIENTAS_MESA = []
TIER_MESA = {}

reiniciar()
