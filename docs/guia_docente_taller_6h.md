# Guía Docente: Taller de IA Aplicada a Empresas (6 horas)

> **Público:** Dirección, mandos funcionales y equipos de PYME / Escuela de Negocios (perfil no técnico).  
> **Metodología:** Ciclo activo **Conecta → Muestra → Haz → Revisa → Cierra** con **≥ 60 % de práctica guiada** sobre casos **100 % sintéticos**.  
> **Contingencia TI (Ruta B):** Todos los laboratorios pueden ejecutarse sin privilegios de administrador ni GPU.

---

## Estructura de 3 bloques (2 h cada uno)

| Bloque | Objetivo operativo | Laboratorio | Entregable evaluable | Plan B ante bloqueo TI |
|---|---|---|---|---|
| **Bloque 1 (2 h)** | Evitar fugas de PII, nóminas y secretos comerciales antes de abrir un chat IA | **Lab 1 · Semáforo de privacidad** (`30` casos sintéticos) | Tabla clasificada + regla de anonimización | Clasificador offline en Python o ficha impresa en PDF |
| **Bloque 2 (2 h)** | Sustituir respuestas «convincentes» sin fuente por consultas con cita literal y abstención `NO CONSTA` | **Lab 2 · Q&A normativo con citas** (`24` consultas, `8` fuera de alcance) | Plantilla de prompt de 5 partes + auditoría de `NO CONSTA` | Plantilla estándar de proyecto web sin conectores externos |
| **Bloque 3 (2 h)** | Auditar tablas y KPIs antes de llevar cifras a Dirección | **Lab 3 · Auditoría tabular celda a celda** (`480` filas con trampas) | Informe de 1 página con incidencias y margen neto corregido | Carga de CSV sintético en modo solo lectura |

---

## Rúbrica analítica de cierre (0–12 puntos)

| Criterio | 0 puntos | 1 punto | 2 puntos | 3 puntos |
|---|---|---|---|---|
| **1. Clasificación de privacidad** | Envía datos `ROJO` sin filtro | Identifica PII básica pero falla `AMBAR` | 0 fugas `ROJO`, ≤ 2 dudas `AMBAR` | Cero fugas `ROJO` y anonimización correcta |
| **2. Estructura de prompt (5 partes)** | Pregunta vaga de una línea | Incluye rol/tarea sin formato ni regla | 4–5 partes, cita la fuente sin abstención | 5 partes + cita literal + regla `NO CONSTA` |
| **3. Control tabular de anomalías** | Toma cifras brutas sin revisar | Detecta formato `€` o duplicados parciales | Limpia formato y duplicados sin abonos/`NaN` | Cuadra ventas brutas, abonos, duplicados y `NaN` |
| **4. Defensa oral (3–5 min)** | No justifica de dónde sale una cifra | Lectura mecánica del resultado | Explica límites del caso con alguna duda | Traza cualquier dato a su cláusula o fila exacta |
