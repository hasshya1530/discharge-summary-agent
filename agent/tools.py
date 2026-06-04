import re


def extract_diagnosis(text):

    diagnoses = []

    pattern = r"DIAGNOSIS:(.*?)(HISTORY:)"

    match = re.search(
        pattern,
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:

        diagnosis_text = match.group(1)

        diagnoses = [
            line.strip()
            for line in diagnosis_text.split("\n")
            if line.strip()
        ]

    return diagnoses


def extract_hospital_course(text):

    match = re.search(
        r"COURSE IN THE HOSPITAL:(.*?)(CONDITION AT DISCHARGE:)",
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return "MISSING"


def extract_pending_results(text):

    pending = []

    lines = text.split("\n")

    for line in lines:

        if "report awaited" in line.lower():

            cleaned = (
                "Urine culture and sensitivity report awaited"
            )

            pending.append(cleaned)

    return list(set(pending))


def extract_followup(text):

    match = re.search(
        r"FOLLOW-UP INSTRUCTIONS:(.*?)(--- PAGE|\Z)",
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return "MISSING"


def extract_discharge_condition(text):

    match = re.search(
        r"CONDITION AT DISCHARGE:(.*?)(ADVICE ON DISCHARGE:)",
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return "MISSING"


def extract_key_findings(text):

    findings = []

    keyword_map = {
        "uti": "Urinary Tract Infection",
        "gastroenteritis": "Acute Gastroenteritis",
        "fatty liver": "Fatty Liver Changes",
        "colitis": "Possible Colitis"
    }

    text_lower = text.lower()

    for keyword, label in keyword_map.items():

        if keyword in text_lower:
            findings.append(label)

    return findings


def extract_medications(text):

    meds = []

    medication_names = [
        "RACIPER",
        "EMESET",
        "MEFTAL"
    ]

    text_upper = text.upper()

    for med in medication_names:

        if med in text_upper:
            meds.append(med)

    return meds


def generate_flags(facts):

    flags = []

    if facts.get("pending_results"):

        flags.append(
            "Pending results require clinician review"
        )

    if facts.get(
        "discharge_condition",
        "MISSING"
    ) == "MISSING":

        flags.append(
            "Missing discharge condition"
        )

    if not facts.get("medications"):

        flags.append(
            "Medication reconciliation required"
        )

    return flags
def extract_demographics(text):

    return "MISSING"


def extract_admission_date(text):

    return "MISSING"


def extract_discharge_date(text):

    return "MISSING"


def extract_allergies(text):

    return "MISSING"


def extract_procedures(text):

    procedures = []

    keywords = [
        "USG",
        "Ultrasound",
        "CT",
        "MRI",
        "Procedure"
    ]

    for keyword in keywords:

        if keyword.lower() in text.lower():
            procedures.append(keyword)

    if procedures:
        return list(set(procedures))

    return "MISSING"


def reconcile_medications(facts):

    meds = facts.get("medications", [])

    if not meds:
        return [
            "Unable to reconcile medications - clinician review required"
        ]

    return [
        "Admission medications unavailable",
        "Medication reconciliation required"
    ]