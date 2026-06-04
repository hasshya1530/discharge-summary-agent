def format_field(value):

    if isinstance(value, list):

        if not value:
            return "MISSING"

        return "\n".join(
            f"- {item}" for item in value
        )

    if value is None:
        return "MISSING"

    return str(value)


def generate_summary(facts):

    demographics = format_field(
        facts.get("demographics", "MISSING")
    )

    admission_date = format_field(
        facts.get("admission_date", "MISSING")
    )

    discharge_date = format_field(
        facts.get("discharge_date", "MISSING")
    )

    diagnosis = format_field(
        facts.get("diagnosis", "MISSING")
    )

    hospital_course = format_field(
        facts.get("hospital_course", "MISSING")
    )

    procedures = format_field(
        facts.get("procedures", "MISSING")
    )

    allergies = format_field(
        facts.get("allergies", "MISSING")
    )

    medications = format_field(
        facts.get("medications", "MISSING")
    )

    medication_reconciliation = format_field(
        facts.get(
            "medication_reconciliation",
            "MISSING"
        )
    )

    key_findings = format_field(
        facts.get("key_findings", "MISSING")
    )

    pending_results = format_field(
        facts.get("pending_results", "MISSING")
    )

    follow_up = format_field(
        facts.get("follow_up", "MISSING")
    )

    discharge_condition = format_field(
        facts.get(
            "discharge_condition",
            "MISSING"
        )
    )

    flags = format_field(
        facts.get("flags", [])
    )

    summary = f"""
DISCHARGE SUMMARY DRAFT
====================================

PATIENT DEMOGRAPHICS:
{demographics}

ADMISSION DATE:
{admission_date}

DISCHARGE DATE:
{discharge_date}

PRINCIPAL / SECONDARY DIAGNOSES:
{diagnosis}

HOSPITAL COURSE:
{hospital_course}

PROCEDURES:
{procedures}

ALLERGIES:
{allergies}

KEY FINDINGS:
{key_findings}

DISCHARGE MEDICATIONS:
{medications}

MEDICATION RECONCILIATION:
{medication_reconciliation}

PENDING RESULTS:
{pending_results}

FOLLOW UP:
{follow_up}

DISCHARGE CONDITION:
{discharge_condition}

CLINICIAN FLAGS:
{flags}

NOTE:
This draft is generated automatically and
requires clinician review before finalization.
"""

    return summary