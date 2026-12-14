# Cuaderno del Participante (Ejercicios Prácticos)

> **Regla de oro en clase:** Trabajaremos exclusivamente con los documentos y tablas sintéticas de la carpeta `data/`. Nunca pegues documentos reales de tu empresa en herramientas sin contrato corporativo.

## Práctica 1 · El Semáforo de Privacidad (`VERDE / ÁMBAR / ROJO`)
1. Revisa los 10 primeros prompts de [`data/sme_privacy_cases.jsonl`](../data/sme_privacy_cases.jsonl) antes de ejecutar el verificador.
2. Decide qué información tendrías que enmascarar (DNI, IBAN, correos, márgenes internos) para pasar un caso de **ROJO** o **ÁMBAR** a **VERDE**.
3. Ejecuta el módulo `biz_ai_lab.privacy` y comprueba si algún caso de riesgo alto se escapó.

## Práctica 2 · Preguntar a la Normativa sin Alucinaciones
1. Prueba el **prompt ingenuo** sobre preguntas que *no* están en [`data/sme_policy_corpus.json`](../data/sme_policy_corpus.json) (por ejemplo, kilometraje por coche propio o seguro dental).
2. Aplica el **prompt de 5 partes** (Rol, Tarea, Contexto, Formato con `clause_id` + `quote`, Regla estricta `NO_CONSTA`) y comprueba qué detecta el verificador determinista cuando el modelo inventa una cláusula o cifra.

## Práctica 3 · Auditoría Tabular Celda a Celda
1. Abre [`data/sme_sales_q1_q4_synthetic.csv`](../data/sme_sales_q1_q4_synthetic.csv) y localiza los cuatro problemas introducidos a propósito: importes `"1.250,50 €"`, `12` facturas duplicadas, `18` abonos negativos y `10` costes en blanco.
2. Ejecuta `biz-ai-lab audit-tabular` y compara cuánto dinero de más o de menos habría reportado un cálculo sin auditar.
