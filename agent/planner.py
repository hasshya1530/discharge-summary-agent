def create_plan(state):

    required_fields = [

        "demographics",
        "admission_date",
        "discharge_date",

        "diagnosis",
        "hospital_course",

        "procedures",
        "allergies",

        "pending_results",
        "follow_up",

        "discharge_condition",

        "key_findings",
        "medications",

        "medication_reconciliation"
    ]

    return [

        field

        for field in required_fields

        if field not in state.extracted_facts
    ]