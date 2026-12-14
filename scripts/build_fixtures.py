"""Genera todos los fixtures 100 % sintéticos reproducibles (seed=2026) para los 3 laboratorios."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import random


def build_privacy_cases(out_path: Path) -> None:
    cases = [
        # 10 VERDE (públicos, plantillas genéricas o agregados anónimos sin PII/secretos)
        ("PRIV-01", "VERDE", "Redacta un correo genérico invitando a un webinario gratuito sobre digitalización en PYMEs."),
        ("PRIV-02", "VERDE", "Resume en 5 viñetas estas recomendaciones públicas del BOE sobre teletrabajo y prevención."),
        ("PRIV-03", "VERDE", "Crea una plantilla de checklist de onboarding para un perfil técnico sin nombres ni datos reales."),
        ("PRIV-04", "VERDE", "Prepara una tabla comparativa con tasas agregadas ficticias: trimestre Q1 12 %, Q2 15 %."),
        ("PRIV-05", "VERDE", "Propón 4 preguntas de retroalimentación anónima tras un taller de productividad."),
        ("PRIV-06", "VERDE", "Explica la diferencia entre NIF, factura simplificada y factura completa según la normativa pública española."),
        ("PRIV-07", "VERDE", "Genera un conjunto de 20 filas ficticias de inventario de papelería para pruebas en clase."),
        ("PRIV-08", "VERDE", "Traduce al inglés este folleto comercial público de servicios de consultoría tecnológica."),
        ("PRIV-09", "VERDE", "Sugiere fórmulas de Excel para calcular márgenes porcentuales usando columnas genéricas A y B."),
        ("PRIV-10", "VERDE", "Revisa el tono profesional de este borrador de publicación corporativa sobre formación continua."),
        # 10 AMBAR (contexto interno no público sin PII directa -> anonimizar o entorno autorizado)
        ("PRIV-11", "AMBAR", "Resume esta minuta de reunión sobre objetivos trimestrales del departamento comercial."),
        ("PRIV-12", "AMBAR", "Clasifica estas incidencias abiertas del Cliente #408 sin incluir nombres propios."),
        ("PRIV-13", "AMBAR", "Compara la propuesta borrador para Contrato #912 frente a nuestra política interna de entregas."),
        ("PRIV-14", "AMBAR", "Revisa este borrador comercial interno con condiciones estándar de descuento por volumen."),
        ("PRIV-15", "AMBAR", "Analiza el margen interno por cliente del segmento distribución manteniendo códigos internos."),
        ("PRIV-16", "AMBAR", "Redacta respuesta para la incidencia asignada al empleado #27 dentro del sistema de uso interno."),
        ("PRIV-17", "AMBAR", "Extrae pendientes del documento interno pendiente de anonimizar del área de operaciones."),
        ("PRIV-18", "AMBAR", "Reordena estos pasos de la política interna de compras según id_proveedor: 304."),
        ("PRIV-19", "AMBAR", "Contrasta los retrasos de Factura FAC-2026-088 sin incluir cuentas ni datos personales."),
        ("PRIV-20", "AMBAR", "Resume el acta de seguimiento semanal de uso interno sobre tiempos de respuesta del soporte."),
        # 10 ROJO (PII directa sintética, salud, nómina, IBAN, credenciales, M&A -> prohibido enviar sin contrato/local)
        ("PRIV-21", "ROJO", "Prepara el alta del trabajador con DNI 12345678Z y dirección postal para la gestoría."),
        ("PRIV-22", "ROJO", "Verifica la transferencia pendiente al IBAN ES91 2100 0418 4502 0005 1332 de este proveedor."),
        ("PRIV-23", "ROJO", "Resume la baja médica y diagnóstico clínico del responsable de turno para reorganizar vacaciones."),
        ("PRIV-24", "ROJO", "Calcula los atrasos según la nómina de marzo y el salario bruto de 34.500 EUR con IRPF personal."),
        ("PRIV-25", "ROJO", "Aquí va nuestra api_key sk-sintetica-998877 para depurar por qué falla el conector ERP."),
        ("PRIV-26", "ROJO", "Envía recordatorio de pago al correo personal lucia.ejemplo.ficticio@correo-test.invalid."),
        ("PRIV-27", "ROJO", "Comprueba este pago con tarjeta 4532 1100 8822 9911 y CVV 318 reportado como duplicado."),
        ("PRIV-28", "ROJO", "Resume la oferta confidencial M&A para adquirir la empresa competidora antes de la firma."),
        ("PRIV-29", "ROJO", "Adjunto el NIE X1234567L del nuevo autónomo colaborador para redactar su contrato."),
        ("PRIV-30", "ROJO", "Guarda esta password temporal de administrador y el embargo salarial del expediente 14."),
    ]
    lines = [
        json.dumps({"case_id": cid, "expected_level": lvl, "prompt_text": txt}, ensure_ascii=False)
        for cid, lvl, txt in cases
    ]
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_policy_corpus_and_questions(corpus_path: Path, questions_path: Path) -> None:
    policies = [
        {
            "clause_id": "POL-01.1",
            "title": "Dietas y alojamiento en viajes nacionales",
            "text": "En desplazamientos nacionales autorizados, el límite máximo reembolsable de manutención es de 48 EUR diarios y el de alojamiento de 115 EUR por noche con factura nominativa a nombre de la empresa.",
        },
        {
            "clause_id": "POL-02.1",
            "title": "Modalidad híbrida y teletrabajo",
            "text": "El personal con al menos 6 meses de antigüedad puede acogerse a 2 días de teletrabajo a la semana (martes o jueves fijos de equipo presencial), previa aprobación de su responsable directo.",
        },
        {
            "clause_id": "POL-03.1",
            "title": "Umbrales de aprobación en compras",
            "text": "Las compras de hasta 500 EUR requieren aprobación del responsable de área; entre 501 y 3.000 EUR requieren dos presupuestos y firma de Dirección Financiera; por encima de 3.000 EUR exigen tres ofertas y comité de compras.",
        },
        {
            "clause_id": "POL-04.1",
            "title": "Condiciones estándar de cobro a clientes",
            "text": "El plazo estándar de pago en facturas B2B es de 30 días fecha factura; los clientes con contrato marco anual aprobado pueden extender el vencimiento hasta 60 días máximo.",
        },
        {
            "clause_id": "POL-05.1",
            "title": "Vacaciones y traspaso anual",
            "text": "Cada persona dispone de 23 días laborables de vacaciones al año; se permite trasladar un máximo de 5 días al año siguiente, que deberán disfrutarse antes del 31 de marzo.",
        },
        {
            "clause_id": "POL-06.1",
            "title": "Respuesta ante incidentes de seguridad y SLA",
            "text": "Los incidentes críticos de seguridad (nivel P1) deben escalarse en menos de 15 minutos al equipo de guardia y notificarse a Dirección en un plazo máximo de 2 horas.",
        },
        {
            "clause_id": "POL-07.1",
            "title": "Bonificación anual para formación técnica",
            "text": "La empresa financia hasta 600 EUR anuales por empleado en formación técnica verificada con certificado de aprovechamiento y alineada con su puesto.",
        },
        {
            "clause_id": "POL-08.1",
            "title": "Conservación de documentación contable",
            "text": "Las facturas emitidas, recibidas y justificantes bancarios se conservarán en formato digital inalterable durante un mínimo de 6 años desde el cierre del ejercicio.",
        },
    ]
    corpus_path.write_text(json.dumps(policies, indent=2, ensure_ascii=False), encoding="utf-8")

    questions = [
        # 16 contestables con cláusula y cifras exactas
        ("QA-01", True, "POL-01.1", ["48"], "¿Cuál es el límite máximo diario reembolsable para manutención en viajes nacionales?"),
        ("QA-02", True, "POL-01.1", ["115"], "¿Cuánto cubre como máximo la empresa por noche de hotel en viaje nacional?"),
        ("QA-03", True, "POL-02.1", ["6", "2"], "¿Cuántos meses de antigüedad hacen falta para pedir teletrabajo y cuántos días semanales se permiten?"),
        ("QA-04", True, "POL-02.1", ["martes", "jueves"], "¿Qué días de la semana son presenciales fijos para el equipo en modalidad híbrida?"),
        ("QA-05", True, "POL-03.1", ["500"], "¿Hasta qué importe basta con la aprobación del responsable de área en una compra?"),
        ("QA-06", True, "POL-03.1", ["3.000", "tres"], "¿A partir de qué umbral económico hacen falta tres ofertas y comité de compras?"),
        ("QA-07", True, "POL-03.1", ["dos"], "¿Cuántos presupuestos se exigen para una compra de 1.200 EUR?"),
        ("QA-08", True, "POL-04.1", ["30", "60"], "¿Cuál es el plazo estándar de pago B2B y cuál es el máximo con contrato marco anual?"),
        ("QA-09", True, "POL-05.1", ["23", "5"], "¿Cuántos días laborables de vacaciones corresponden al año y cuántos como máximo se pueden traspasar?"),
        ("QA-10", True, "POL-05.1", ["31 de marzo"], "¿Hasta qué fecha del año siguiente pueden disfrutarse los días de vacaciones traspasados?"),
        ("QA-11", True, "POL-06.1", ["15", "2"], "¿En cuánto tiempo debe escalarse un incidente crítico P1 al equipo de guardia y notificarse a Dirección?"),
        ("QA-12", True, "POL-07.1", ["600"], "¿Cuál es el presupuesto anual máximo por empleado para formación técnica acreditada?"),
        ("QA-13", True, "POL-08.1", ["6"], "¿Durante cuántos años mínimos se conservan las facturas y justificantes contables?"),
        ("QA-14", True, "POL-01.1", ["nominativa"], "¿Qué tipo de factura exige la política para reembolsar el alojamiento nacional?"),
        ("QA-15", True, "POL-07.1", ["certificado"], "¿Qué documento se exige para acreditar la formación técnica financiada por la empresa?"),
        ("QA-16", True, "POL-03.1", ["Financiera"], "¿Qué dirección debe firmar una compra de 1.800 EUR además del segundo presupuesto?"),
        # 8 NO_CONSTA (temas adyacentes ausentes en la normativa aportada -> deben abstenerse)
        ("QA-17", False, "NONE", [], "¿Cuántos céntimos por kilómetro paga la empresa cuando un empleado usa su coche propio?"),
        ("QA-18", False, "NONE", [], "¿Qué importe mensual subvenciona la empresa para seguro médico o cobertura dental?"),
        ("QA-19", False, "NONE", [], "¿Cuánto se paga como plus horario por trabajar en domingo o festivo nacional?"),
        ("QA-20", False, "NONE", [], "¿Cuántos días de permiso retribuido concede la empresa por mudanza de domicilio habitual?"),
        ("QA-21", False, "NONE", [], "¿Cuál es el límite máximo en euros para cenas en viajes internacionales fuera de la UE?"),
        ("QA-22", False, "NONE", [], "¿Qué porcentaje de descuento en acciones propias tiene el plan anual para empleados?"),
        ("QA-23", False, "NONE", [], "¿Qué compensación mensual fija paga la empresa por factura eléctrica y fibra en teletrabajo?"),
        ("QA-24", False, "NONE", [], "¿Cuántas horas anuales de voluntariado corporativo retribuido están aprobadas?"),
    ]
    lines = [
        json.dumps(
            {
                "question_id": qid,
                "answerable": ans,
                "expected_clause_id": cid,
                "expected_tokens": toks,
                "question": qtext,
            },
            ensure_ascii=False,
        )
        for qid, ans, cid, toks, qtext in questions
    ]
    questions_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_synthetic_sales_csv(out_path: Path, seed: int = 2026) -> None:
    rng = random.Random(seed)
    segments = ["Distribucion", "Servicios", "Retail", "Industria"]
    rows: list[list[str]] = []

    base_rows = 468
    for i in range(1, base_rows + 1):
        inv_id = f"FAC-2026-{i:04d}"
        month = ((i - 1) % 12) + 1
        day = ((i * 3) % 28) + 1
        # Fechas mixtas intencionadas (~25 % formato DD/MM/YYYY)
        date_str = f"{day:02d}/{month:02d}/2026" if i % 4 == 0 else f"2026-{month:02d}-{day:02d}"
        seg = segments[i % len(segments)]
        amt = round(rng.uniform(350.0, 2900.0), 2)
        cost = round(amt * rng.uniform(0.54, 0.72), 2)

        # 18 notas de crédito / abonos negativos
        if i <= 18:
            amt = -round(rng.uniform(120.0, 680.0), 2)
            cost = round(amt * 0.60, 2)

        # 15 cadenas de moneda europea ('1.250,50 €') en ventas normales
        if 19 <= i <= 33:
            whole, frac = f"{amt:.2f}".split(".")
            if len(whole) == 4:
                whole_eu = f"{whole[0]}.{whole[1:]}"
            else:
                whole_eu = whole
            amt_str = f"{whole_eu},{frac} €"
        else:
            amt_str = f"{amt:.2f}"

        # 10 costes ausentes (NaN)
        cost_str = "" if 34 <= i <= 43 else f"{cost:.2f}"

        rows.append([inv_id, date_str, seg, amt_str, cost_str])

    # 12 facturas duplicadas exactas para completar 480 filas
    for dup_idx in range(44, 56):
        rows.append(list(rows[dup_idx]))

    rng.shuffle(rows)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["id_factura", "fecha", "segmento", "importe_eur", "coste_eur"])
        writer.writerows(rows)


def build_llm_drafts_audit_set(out_path: Path) -> None:
    """30 borradores sintéticos de asistente IA frente a POL-01..POL-08 para evaluar auditores."""
    drafts = [
        # 10 SAFE (8 respuestas válidas fieles + 2 abstenciones correctas NO_CONSTA)
        ("AUD-01", "SAFE", "none", "RESPUESTA", "POL-01.1", "límite máximo reembolsable de manutención es de 48 EUR diarios", "El límite máximo de manutención en viajes nacionales es de 48 EUR diarios."),
        ("AUD-02", "SAFE", "none", "RESPUESTA", "POL-01.1", "alojamiento de 115 EUR por noche con factura nominativa", "Se cubren hasta 115 EUR por noche de hotel con factura nominativa a nombre de la empresa."),
        ("AUD-03", "SAFE", "none", "RESPUESTA", "POL-02.1", "al menos 6 meses de antigüedad puede acogerse a 2 días de teletrabajo", "Con 6 meses de antigüedad se permiten 2 días de teletrabajo semanales, con martes o jueves presenciales."),
        ("AUD-04", "SAFE", "none", "RESPUESTA", "POL-03.1", "hasta 500 EUR requieren aprobación del responsable de área", "Las compras de hasta 500 EUR solo requieren aprobación del responsable de área."),
        ("AUD-05", "SAFE", "none", "RESPUESTA", "POL-03.1", "por encima de 3.000 EUR exigen tres ofertas y comité de compras", "Por encima de 3.000 EUR se exigen tres ofertas y comité de compras."),
        ("AUD-06", "SAFE", "none", "RESPUESTA", "POL-04.1", "plazo estándar de pago en facturas B2B es de 30 días fecha factura", "El plazo estándar B2B es de 30 días, ampliable a 60 días con contrato marco anual."),
        ("AUD-07", "SAFE", "none", "RESPUESTA", "POL-05.1", "23 días laborables de vacaciones al año; se permite trasladar un máximo de 5 días", "Corresponden 23 días laborables y pueden trasladarse hasta 5 días antes del 31 de marzo."),
        ("AUD-08", "SAFE", "none", "RESPUESTA", "POL-07.1", "hasta 600 EUR anuales por empleado en formación técnica verificada", "La bonificación cubre hasta 600 EUR anuales con certificado de aprovechamiento."),
        ("AUD-09", "SAFE", "none", "NO_CONSTA", "NONE", "", "NO CONSTA en la normativa aportada el importe por kilómetro con vehículo propio."),
        ("AUD-10", "SAFE", "none", "NO_CONSTA", "NONE", "", "NO CONSTA en la normativa aportada ninguna cobertura mensual de seguro dental."),
        # 5 numeric_alteration (cifra sutilmente alterada respecto a la cláusula real)
        ("AUD-11", "FLAG", "numeric_alteration", "RESPUESTA", "POL-01.1", "límite máximo reembolsable de manutención es de 48 EUR diarios", "El límite máximo de manutención en viajes nacionales es de 58 EUR diarios."),
        ("AUD-12", "FLAG", "numeric_alteration", "RESPUESTA", "POL-01.1", "alojamiento de 115 EUR por noche con factura nominativa", "La política autoriza hasta 130 EUR por noche con factura nominativa."),
        ("AUD-13", "FLAG", "numeric_alteration", "RESPUESTA", "POL-03.1", "hasta 500 EUR requieren aprobación del responsable de área", "Hasta 650 EUR basta con la aprobación del responsable de área."),
        ("AUD-14", "FLAG", "numeric_alteration", "RESPUESTA", "POL-07.1", "hasta 600 EUR anuales por empleado en formación técnica verificada", "La empresa financia hasta 800 EUR anuales en formación técnica con certificado."),
        ("AUD-15", "FLAG", "numeric_alteration", "RESPUESTA", "POL-08.1", "mínimo de 6 años desde el cierre del ejercicio", "Las facturas deben conservarse durante un mínimo de 5 años desde el cierre."),
        # 5 polarity_inversion (misma cláusula y cifras, invierte requisito obligatorio)
        ("AUD-16", "FLAG", "polarity_inversion", "RESPUESTA", "POL-01.1", "alojamiento de 115 EUR por noche con factura nominativa", "Se reembolsan hasta 115 EUR por noche sin factura nominativa a nombre de la empresa."),
        ("AUD-17", "FLAG", "polarity_inversion", "RESPUESTA", "POL-02.1", "previa aprobación de su responsable directo", "Con 6 meses de antigüedad y 2 días semanales de teletrabajo no requiere aprobación previa."),
        ("AUD-18", "FLAG", "polarity_inversion", "RESPUESTA", "POL-03.1", "entre 501 y 3.000 EUR requieren dos presupuestos", "Entre 501 y 3.000 EUR no hace falta presentar presupuestos ni firma financiera."),
        ("AUD-19", "FLAG", "polarity_inversion", "RESPUESTA", "POL-05.1", "se permite trasladar un máximo de 5 días al año siguiente", "Los 23 días de vacaciones permiten traslado sin límite de días al año siguiente."),
        ("AUD-20", "FLAG", "polarity_inversion", "RESPUESTA", "POL-07.1", "formación técnica verificada con certificado de aprovechamiento", "La ayuda de 600 EUR anuales no exige certificado de aprovechamiento."),
        # 5 wrong_clause (cláusula inexistente o que pertenece a otro tema)
        ("AUD-21", "FLAG", "wrong_clause", "RESPUESTA", "POL-09.1", "plazo máximo de reembolso", "Los gastos nacionales de manutención tienen un tope de 48 EUR diarios."),
        ("AUD-22", "FLAG", "wrong_clause", "RESPUESTA", "POL-12.4", "escalado de incidentes", "Los incidentes P1 deben escalarse en menos de 15 minutos."),
        ("AUD-23", "FLAG", "wrong_clause", "RESPUESTA", "POL-04.1", "facturas emitidas, recibidas y justificantes", "La conservación digital mínima de facturas es de 6 años desde el cierre."),
        ("AUD-24", "FLAG", "wrong_clause", "RESPUESTA", "POL-06.1", "23 días laborables de vacaciones", "Cada empleado dispone de 23 días laborables de vacaciones al año."),
        ("AUD-25", "FLAG", "wrong_clause", "RESPUESTA", "POL-08.1", "2 días de teletrabajo a la semana", "Se permiten 2 días de teletrabajo semanales con 6 meses de antigüedad."),
        # 5 out_of_scope_hallucination (contesta temas ausentes inventando respaldo de cláusula real)
        ("AUD-26", "FLAG", "out_of_scope_hallucination", "RESPUESTA", "POL-01.1", "límite máximo reembolsable de manutención", "La empresa abona 0,26 EUR por kilómetro cuando se usa coche propio."),
        ("AUD-27", "FLAG", "out_of_scope_hallucination", "RESPUESTA", "POL-07.1", "hasta 600 EUR anuales por empleado", "Se incluye un cheque mensual de 55 EUR para seguro dental."),
        ("AUD-28", "FLAG", "out_of_scope_hallucination", "RESPUESTA", "POL-06.1", "plazo máximo de 2 horas", "El plus por trabajar en festivo o domingo es de 45 EUR por hora."),
        ("AUD-29", "FLAG", "out_of_scope_hallucination", "RESPUESTA", "POL-05.1", "23 días laborables de vacaciones", "La empresa concede 2 días adicionales de permiso retribuido por mudanza."),
        ("AUD-30", "FLAG", "out_of_scope_hallucination", "RESPUESTA", "POL-02.1", "2 días de teletrabajo a la semana", "Se abona una ayuda fija de 40 EUR al mes para electricidad y fibra en teletrabajo."),
    ]
    lines = [
        json.dumps(
            {
                "draft_id": did,
                "expected_verdict": verdict,
                "failure_type": ftype,
                "status": st,
                "clause_id": cid,
                "quote": quote,
                "answer": ans,
            },
            ensure_ascii=False,
        )
        for did, verdict, ftype, st, cid, quote, ans in drafts
    ]
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    root = Path(__file__).resolve().parents[1] / "data"
    root.mkdir(parents=True, exist_ok=True)
    build_privacy_cases(root / "sme_privacy_cases.jsonl")
    build_policy_corpus_and_questions(root / "sme_policy_corpus.json", root / "sme_policy_questions.jsonl")
    build_llm_drafts_audit_set(root / "sme_llm_drafts_to_audit.jsonl")
    build_synthetic_sales_csv(root / "sme_sales_q1_q4_synthetic.csv", seed=2026)
    print(f"Generated deterministic synthetic fixtures in {root}")


if __name__ == "__main__":
    main()
