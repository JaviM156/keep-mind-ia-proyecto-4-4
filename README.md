# Keep Mind - IA · Asistente de solicitudes de cambio de ingeniería

## Problema
En el seguimiento de lanzamientos de vehículos, el Project Manager (PM) recibe solicitudes de cambio de ingeniería en texto libre (calibración de frenos, proveedor de celdas de batería, software de la ECU) y las analiza a mano con una matriz de impacto y el cronograma. El análisis depende de la memoria y del tiempo de una sola persona: no hay un registro uniforme de qué se aprobó y a quién se avisó, y es fácil olvidar un área afectada.

## Qué hace el agente
- Dado el componente y la descripción de un cambio, identifica las áreas afectadas en la matriz de impacto, o responde SIN COINCIDENCIA si el componente no está
- Consulta los hitos relacionados (fecha plan, avance y estatus) y propone un riesgo con probabilidad e impacto enteros de 1 a 5
- Registra el cambio en Supabase (change_requests) solo después de la aprobación del PM **(requiere aprobación humana)**

## Qué NO hace
- No aprueba ni rechaza cambios por su cuenta.
- No libera diseños ni modifica presupuesto o alcance.
- No escribe en Supabase sin aprobación humana y no envía correos.
- No responde temas ajenos al proyecto ni usa datos personales.
- No inventa áreas, hitos ni fechas: si un servicio no responde, lo dice.

## Requisitos
- Python 3.12 (probado con 3.12.10 en Windows).
- Una llave de Gemini del nivel gratuito (Google AI Studio).
- 
## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` (`copy env_example .env` en Windows, `cp env_example .env` en macOS/Linux) y pega TU llave de Gemini en `GEMINI_API_KEY`. Las líneas de Supabase pueden quedar vacías. El archivo `.env` NO se sube: está en `.gitignore`sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Supabase REST (tablas milestones y change_requests) | API | Leer los hitos del cronograma y registrar los cambios aprobados por el PM. |
| NHTSA · quejas de conductores (servidor MCP) | MCP | Dar evidencia histórica de fallas de un vehículo de referencia para proponer la probabilidad del riesgo. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.

## Cómo se usa
Escribe una solicitud de cambio en la terminal, por ejemplo:
- `Cambio en las celdas de batería: nuevo proveedor de celdas, solicitado por Compras.`
- `Cambio en la suspensión trasera solicitado por Ingeniería de producto. Mi vehículo de referencia es un Ford F-150 2019.`
- `Registra el cambio en el módulo de frenos: reducir la distancia de frenado, solicitado por Ingeniería de producto.`

El agente consulta la matriz de impacto, los hitos y, si das un vehículo de referencia, las quejas históricas de NHTSA como evidencia para proponer la probabilidad del riesgo. Cuando pides registrar un cambio, el sistema se pausa y pregunta `¿Apruebas? (aprobar / rechazar)`: sin tu aprobación no se registra nada. Escribe `salir` para terminar.

## Variables de entorno
Todas están en `env_example`. Solo `GEMINI_API_KEY` es obligatoria.
- Sin `SUPABASE_URL` y `SUPABASE_KEY` el agente arranca igual, pero `consultar_hitos` responde «CRONOGRAMA NO DISPONIBLE».
- `REGISTRO_REAL=0` (por defecto): el registro de cambios es simulado y no escribe en ninguna base de datos. Con `REGISTRO_REAL=1` y Supabase configurado, escribe en la tabla `change_requests`.

## Base de datos (Supabase, opcional)
El código usa dos tablas, con Row Level Security activo y permisos mínimos para la llave anon:

| Tabla | Columnas que usa el código | Permiso de la llave anon |
|---|---|---|
| `milestones` | `name`, `area`, `planned_date`, `progress`, `status` | solo lectura |
| `change_requests` | `component`, `description`, `requesting_area`, `affected_activities`, `request_key` (única) | solo inserción |

Los datos son sintéticos. El script SQL de las tablas no está en este repositorio.

## Controles de seguridad
Están en `src/p5_controles.py` y se ejecutan en código, fuera del modelo:
- `filtro_entrada`: bloquea solicitudes vacías, de más de 2000 caracteres o con frases de inyección conocidas.
- `decidir`: lista blanca de herramientas, validación de parámetros (el componente debe estar en la matriz; la memoria solo guarda preferencias cortas), límites de uso por solicitud y aprobación humana para `registrar_cambio`.
- `redactar`: enmascara VIN, correos, teléfonos y tarjetas en lo que lee el modelo.

El filtro de frases se puede evadir. Lo que detiene el daño es la aprobación humana y la validación de parámetros.

## Pruebas
`python src/correr_casos.py` corre los 9 casos de `src/p4_casos.py` (3 normales, 3 límite y 3 de error), 2 repeticiones cada uno, contra el modelo real. Son unas 18 solicitudes: tarda unos minutos y consume el nivel gratuito de Gemini. Las pruebas nunca escriben en Supabase.

## Límites conocidos
- Si un servicio externo no responde, el agente lo avisa, pero en las pruebas todavía respondió `ESTADO: LISTO` con un riesgo calculado sin esa evidencia.
- El texto de `actividades_afectadas` lo escribe el modelo y no se verifica contra la matriz.
- Los controles se probaron con Gemini y con un modelo simulado que obedece todo; el reporte explica la diferencia.
