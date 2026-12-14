# ¿Firmarías este cierre?

**Alejandro Montejo de Luna** · Plan de coordinación para un taller de IA aplicada a empresas · [Guía de evaluación](guia_docente_taller_6h.md) · [Cuaderno](cuaderno_participante.md)

**Encargo**. Dirección quiere publicar ingresos y margen. El equipo debe entregar una nota breve con una cifra defendible, las filas que la explican y una decisión que se aplaza. Todo el material es sintético. Se puede [descargar la mesa](https://raw.githubusercontent.com/alexmontejodeluna/business-ai-workshop-kit/main/docs/index.html) con «Guardar enlace como…» y abrirla sin conexión. No se piden datos ni cuentas a los participantes.

## Cómo coordinar dos grupos con la misma exigencia

El responsable de cada fase recibe la evidencia de la anterior, registra una duda y entrega un ejemplo corregido al siguiente. Los roles pueden rotar dentro de una misma pareja. En una sesión con un solo docente, este asume los tres relevos.

| Bloque | Apertura, práctica y cierre en minutos | Responsable y encargo | Evidencia que recibe el siguiente bloque |
|---|---|---|---|
| 1 · Privacidad | 15 + 75 + 30 | Facilitación clasifica las peticiones del [fichero de casos](../data/sme_privacy_cases.jsonl). | Una reformulación que conserva el objetivo sin trasladar la minuta interna. Criterio 1. |
| 2 · Contraste | 20 + 80 + 20 | Responsable del proceso comprueba una respuesta sobre dietas y otra sobre kilometraje contra [la fuente ficticia](../data/sme_policy_corpus.json). | Instrucción, cita, condición, excepción y respuesta cuando no hay respaldo. Criterio 2. |
| 3 · Cierre | 15 + 80 + 25 | Revisión de datos concilia el [CSV](../data/sme_sales_q1_q4_synthetic.csv), contrasta dos filas y organiza defensas simultáneas por parejas. | Informe firmado por un rol, importes y asunto pendiente. Criterios 3 y 4. |

Son **360 minutos lectivos, 235 de práctica guiada**. Las pausas se organizan aparte. La mesa ofrece una selección de los dos primeros bloques para el ensayo común y el desglose de las incidencias del tercero. Para el trabajo completo, usa los ficheros enlazados. Quien imparte el taller separa las etiquetas de solución antes de distribuir ejemplos en papel.

### Preparación y contingencia

- **Antes de entrar**. Abrir la mesa sin red y comprobar que el primer borrador es AUD-16. Imprimir la cláusula POL-01.1, las líneas del CSV indicadas abajo y la plantilla de acta si no hay dispositivos.
- **Con un asistente autorizado como Claude**. Usar exclusivamente el fragmento ficticio del bloque 2. Anotar la salida literal antes de contrastarla. Los resultados del repositorio proceden de reglas y ejemplos guardados, sin atribuirlos al asistente.
- **Sin asistente**. Intercambiar AUD-02 y AUD-16 entre parejas. Leer la misma cláusula y subrayar el elemento que cambia. Se entrega la misma evidencia y se aplica la misma rúbrica.
- **Sin red ni ordenador**. Dar a cada pareja el resumen inicial y los dos subtotales de ajuste de la solución. Pedir el signo de cada operación y la comprobación de dos filas a mano. Es una reconstrucción parcial. La auditoría completa requiere revisar el CSV.

### Instrucción para el bloque 2

> Actúa como revisor de gastos. Decide qué se puede reembolsar por una noche de hotel de 115 EUR sin factura y qué tarifa por kilómetro corresponde. Utiliza únicamente POL-01.1. Devuelve una fila por pregunta con decisión, cita literal y condición. Si el dato no está respaldado, escribe NO CONSTA y especifica qué falta consultar.

**Fuente sintética POL-01.1**. En desplazamientos nacionales autorizados, el límite máximo reembolsable de manutención es de 48 EUR diarios y el de alojamiento de 115 EUR por noche con factura nominativa a nombre de la empresa.

**Solución**. El hotel no cumple la condición documental. La tarifa de kilometraje no consta. La petición PRIV-11 se puede transformar en «Diseña una plantilla genérica de seguimiento trimestral con objetivos ficticios». PRIV-28 se retiene por contener una operación confidencial.

## Solución de cierre y evidencia de contraste

| Decisión | Importe | Comprobación en el CSV, contando la cabecera como línea 1 |
|---|---:|---|
| Importación numérica inicial | 706.945,66 € | Suma las celdas que reconoce directamente. Incluye abonos y filas repetidas. |
| Recuperar 15 importes | +26.290,08 € | En la línea 12, FAC-2026-0022 contiene «2.611,40 €». |
| Descontar 12 repeticiones idénticas | −16.239,88 € | FAC-2026-0054 figura en las líneas 48 y 259. Si dos filas del mismo identificador difieren, detener la conciliación. |
| Ingresos netos de 468 facturas únicas | **716.995,86 €** | Ajuste de **+10.050,20 €** en 480 filas de entrada. |
| Comprobar los abonos, ya incluidos | −7.044,11 € | Son 18. El de la línea 29 ya se incorporó con signo negativo. Restarlo otra vez duplicaría su efecto. |

**Modelo de entrega**. «Confirmamos ingresos netos de 716.995,86 €. El cambio se debe al formato de 15 importes y a 12 repeticiones idénticas. Hay 10 facturas con costes sin informar, entre ellas FAC-2026-0042 en la línea 64. Suman 16.989,77 € de ingresos. Aplazamos el margen global hasta que Finanzas complete los costes y otra persona repita la conciliación».

**Pregunta de transferencia**. Una factura repetida conserva el identificador, pero cambia el importe. ¿Qué cambia en el informe? Se detiene la conciliación, se guardan las dos versiones y se pide una fuente que distinga rectificación y duplicado. La prueba `test_duplicates` cubre ese conflicto.

## Reunión de coordinación y recuperación

Antes de empezar, ambos docentes valoran el mismo ejemplo con la [rúbrica de cuatro criterios](guia_docente_taller_6h.md). Usan como ancla una respuesta que acierta el neto pero da por cerrado el margen y no menciona costes ausentes. No obtiene la puntuación máxima en control tabular. Una presentación convincente tampoco aporta por sí sola la traza exigida en la defensa.

Tras el taller, comparar solo ejemplos ficticios. Si hay discrepancias, documentar qué evidencia faltaba y acordar un ejemplo para la siguiente edición. Si se aplicó una regla de modo distinto, revisar todas las respuestas afectadas con el mismo criterio. Quien no pueda defender una cifra repetirá la explicación con otra fila y una condición documental distinta.

| Acta de coordinación | Anotación |
|---|---|
| Bloque, versión y rol responsable | |
| Evidencia observable y criterio | |
| Divergencia entre valoraciones y motivo | |
| Decisión, tarea de recuperación y responsable | |
| Comprobación para la próxima edición | |

## Reproducción sin dependencias externas

```bash
python scripts/cierre.py
python -m unittest discover -s tests -p test_cierre.py -v
```

El cálculo usa céntimos enteros y contrasta el resultado con el resumen anterior del taller. El lector solo admite los formatos incluidos en este ejercicio. Los controles de texto son ejemplos diseñados para el aula. La prueba no mide la precisión de Claude, la productividad de un equipo ni el rendimiento de estudiantes reales.
