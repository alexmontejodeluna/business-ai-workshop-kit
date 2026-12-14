# Taller Práctico de IA Aplicada a Empresas (`business-ai-workshop-kit`)

[![Tests](https://github.com/alexmontejodeluna/business-ai-workshop-kit/actions/workflows/tests.yml/badge.svg)](https://github.com/alexmontejodeluna/business-ai-workshop-kit/actions/workflows/tests.yml)
[![Licencia: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](pyproject.toml)
[![Ruta B Offline](https://img.shields.io/badge/Aula-Ruta%20B%20100%25%20CPU%20Offline-green.svg)](docs/guia_docente_taller_6h.md)

**[Abrir el taller de cierre en el navegador →](https://alexmontejodeluna.github.io/business-ai-workshop-kit/)** · [Descargar HTML para usar sin conexión](https://github.com/alexmontejodeluna/business-ai-workshop-kit/raw/refs/heads/main/docs/index.html)

## [¿Firmarías este cierre? · Guía de coordinación](docs/coordinacion.md)

**Alejandro Montejo de Luna** · [Mesa interactiva sin conexión](docs/index.html) · [Datos del ejercicio](data/sme_sales_q1_q4_synthetic.csv) · [Pruebas](tests/test_cierre.py)

Dos grupos pueden practicar con Claude o con borradores en papel y entregar las mismas evidencias. La nueva [guía](docs/coordinacion.md) reparte los relevos docentes, dedica **235 de 360 minutos** a práctica guiada e incluye una instrucción lista para usar, soluciones, acta y recuperación. Descarga el archivo HTML y ábrelo en el navegador para ensayar el cierre.

1. Decide qué hacer con una minuta interna y comprueba una respuesta que conserva los 115 € de hotel pero invierte el requisito de factura.
2. En el informe de 480 filas sintéticas, activa cada control por separado. Recuperar **26.290,08 €** y quitar **16.239,88 €** de repeticiones explica el ajuste neto de **+10.050,20 €**. La mesa identifica las filas que justifican cada importe.
3. Defiende qué queda pendiente. Hay **16.989,77 € de ingresos** asociados a diez facturas sin coste informado. Esos ingresos no permiten deducir el coste que falta. No se puede confirmar el margen total.

La conciliación se reproduce con `python scripts/cierre.py` usando solo la biblioteca estándar. Los escenarios no miden el rendimiento de Claude ni el impacto de la formación en empresas.

Kit completo para impartir y evaluar un **taller de 6 horas (3 bloques × 2 h) de IA aplicada a empresas y escuelas de negocios**, diseñado con **Ruta B obligatoria ante bloqueos de TI** (ejecución determinista offline en cualquier equipo sin privilegios de administrador ni GPU) y validado con pruebas automáticas.

![Resumen de los 3 controles del taller de IA aplicada a empresas](assets/business_ai_workshop_overview.png)

> **Transparencia de datos:** Todos los prompts, documentos normativos, borradores de respuesta y 480 filas de ventas de este repositorio son **100 % sintéticos (`seed = 2026`)**. **No contiene ningún dato ni documento de empresas ni alumnado reales.**

---

## 1. Material docente incluido

- **[Guía docente (6 horas)](docs/guia_docente_taller_6h.md):** programación en ciclo activo *Conecta → Muestra → Haz → Revisa → Cierra*, contingencia TI (*Ruta B*) y rúbrica analítica de cierre (`0–12` puntos).
- **[Cuaderno del participante](docs/cuaderno_participante.md):** guía paso a paso para los tres laboratorios prácticos en clase.

---

## 2. Resultados verificados del benchmark (`results/workshop_benchmark.json`)

### Laboratorio 1 · Semáforo de privacidad (`n = 30` casos sintéticos)
Clasificador determinista previo al envío de información a cualquier asistente externo (`10 VERDE`, `10 AMBAR`, `10 ROJO` con DNI/NIE ficticio, IBAN, nómina, salud, credenciales y oferta M&A):
- **Exactitud global:** **`100,0 %` (`30 / 30`)**
- **Detección de riesgo `ROJO` (`recall`):** **`100,0 %` (`10 / 10`, `0` fugas críticas no detectadas)**

### Laboratorio 2 · Auditoría de citas, cifras e inversiones de polaridad (`n = 30` borradores)
Evaluación de **3 auditores automáticos** sobre `30` borradores sintéticos de respuestas corporativas (`10` respuestas fieles/abstenciones `SAFE` + `20` trampas: `5` alteraciones numéricas sutiles, `5` inversiones de requisito/polaridad, `5` cláusulas erróneas o inventadas y `5` alucinaciones fuera de alcance):

| Auditor automático evaluado | Recall trampas | Precisión | F1 | Falsas alarmas (`FPR`) | Qué deja escapar |
|---|---:|---:|---:|---:|---|
| `lexical_overlap_baseline` *(solo vocabulario global)* | `25,0 %` (`5/20`) | `100,0 %` | `0,4000` | `0,0 %` | `0 %` en cambios de cifra, `0 %` en inversión de requisito, `0 %` en cláusula errónea |
| `clause_id_existence_only` *(solo comprobar ID)* | `10,0 %` (`2/20`) | `100,0 %` | `0,1818` | `0,0 %` | Solo caza IDs inventados (`40 %` de `wrong_clause`); falla en el resto (`0 %`) |
| `full_deterministic_auditor` *(ID + cita literal + cifras + soporte + polaridad)* | **`100,0 %` (`20/20`)** | **`100,0 %`** | **`1,0000`** | **`0,0 %` (`0/10`)** | Detecta el `100 %` en las cuatro categorías adversarias sin bloquear borradores válidos |

*(Nota: [`src/biz_ai_lab/citations.py`](src/biz_ai_lab/citations.py) incluye también `LocalChatClient` como adaptador opcional OpenAI-compatible para talleres donde se autorice conectar un modelo local o endpoint interno).*

### Laboratorio 3 · Auditoría tabular celda a celda (`480` filas sintéticas)
Comparativa entre cargar el CSV directamente (`pd.to_numeric(..., errors="coerce")`, sin deduplicar ni separar notas de crédito) frente a la auditoría trazada celda a celda:

- **Trampas detectadas:** **`12`** facturas duplicadas (`468` únicas), **`15`** cadenas europeas con coma y `€` (`"1.250,50 €"`) omitidas por conversión ingenua, **`18`** notas de crédito negativas (`-7.044,11 €`), **`10`** costes ausentes (`NaN`) y **`117`** fechas en formato mixto `DD/MM/YYYY`.
- **Ingreso neto reportado:** resumen ingenuo **`706.945,66 €`** vs. auditoría trazada **`716.995,86 €`** (`724.039,97 €` ventas brutas `− 7.044,11 €` abonos) → **desviación neta oculta de `−10.050,20 €` (`1,40 %`)** y diferencia de margen completo de `−0,10 pp` (`36,78 %` vs `36,88 %`).

---

## 3. Reproducibilidad y pruebas locales

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe scripts\build_fixtures.py
.\.venv\Scripts\python.exe -m biz_ai_lab.cli build-summary
.\.venv\Scripts\python.exe -m biz_ai_lab.cli verify-saved
.\.venv\Scripts\python.exe -m pytest -q
```

La definición de CI con `pytest`, `verify-saved` y `audit-tabular` se encuentra en [`ci/tests.yml`](ci/tests.yml).

---

## 4. Limitaciones honestas

- **Reglas deterministas frente a semántica libre:** el clasificador del Laboratorio 1 y el auditor del Laboratorio 2 usan reglas explícitas en español diseñadas para enseñar controles verificables; frases de negación no contempladas en `POLARITY_FLIP_PHRASES` o sinónimos numéricos redactados con letras requerirían reglas adicionales o verificación híbrida con un LLM autorizado.
- **Datos sintéticos controlados:** las tasas del `100 %` en los tres bloques miden la cobertura del diseño didáctico frente a sus trampas conocidas (`seed = 2026`), no el rendimiento sobre documentos corporativos reales no vistos.

---

## Autor y licencia

Desarrollado y documentado por **Alejandro Montejo de Luna** bajo [licencia MIT](LICENSE).
