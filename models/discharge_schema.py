from pydantic import BaseModel
from typing import List


class DischargeSummary(BaseModel):

    patient_name: str = "MISSING"

    admission_date: str = "MISSING"

    discharge_date: str = "MISSING"

    principal_diagnosis: str = "MISSING"

    secondary_diagnoses: List[str] = []

    hospital_course: str = "MISSING"

    procedures: List[str] = []

    discharge_medications: List[str] = []

    medication_changes: List[str] = []

    allergies: str = "MISSING"

    follow_up_instructions: str = "MISSING"

    pending_results: List[str] = []

    discharge_condition: str = "MISSING"

    clinician_flags: List[str] = []