from agent.planner import create_plan

from agent.tools import (
    extract_demographics,
    extract_admission_date,
    extract_discharge_date,
    extract_diagnosis,
    extract_hospital_course,
    extract_procedures,
    extract_allergies,
    extract_pending_results,
    extract_followup,
    extract_discharge_condition,
    extract_key_findings,
    extract_medications,
    reconcile_medications
)

from agent.tracer import log_step


def run_agent(state):

    while state.current_step < state.max_steps:

        plan = create_plan(state)

        print("\nCurrent Plan:", plan)

        if not plan:

            print("\nAll tasks completed.")
            break

        task = plan[0]

        print("Executing:", task)

        # -------------------------
        # DEMOGRAPHICS
        # -------------------------

        if task == "demographics":

            result = extract_demographics(
                state.pdf_text
            )

            state.extracted_facts[
                "demographics"
            ] = result

        # -------------------------
        # ADMISSION DATE
        # -------------------------

        elif task == "admission_date":

            result = extract_admission_date(
                state.pdf_text
            )

            state.extracted_facts[
                "admission_date"
            ] = result

        # -------------------------
        # DISCHARGE DATE
        # -------------------------

        elif task == "discharge_date":

            result = extract_discharge_date(
                state.pdf_text
            )

            state.extracted_facts[
                "discharge_date"
            ] = result

        # -------------------------
        # DIAGNOSIS
        # -------------------------

        elif task == "diagnosis":

            result = extract_diagnosis(
                state.pdf_text
            )

            state.extracted_facts[
                "diagnosis"
            ] = result

        # -------------------------
        # HOSPITAL COURSE
        # -------------------------

        elif task == "hospital_course":

            result = extract_hospital_course(
                state.pdf_text
            )

            state.extracted_facts[
                "hospital_course"
            ] = result

        # -------------------------
        # PROCEDURES
        # -------------------------

        elif task == "procedures":

            result = extract_procedures(
                state.pdf_text
            )

            state.extracted_facts[
                "procedures"
            ] = result

        # -------------------------
        # ALLERGIES
        # -------------------------

        elif task == "allergies":

            result = extract_allergies(
                state.pdf_text
            )

            state.extracted_facts[
                "allergies"
            ] = result

        # -------------------------
        # PENDING RESULTS
        # -------------------------

        elif task == "pending_results":

            result = extract_pending_results(
                state.pdf_text
            )

            state.extracted_facts[
                "pending_results"
            ] = result

        # -------------------------
        # FOLLOW UP
        # -------------------------

        elif task == "follow_up":

            result = extract_followup(
                state.pdf_text
            )

            state.extracted_facts[
                "follow_up"
            ] = result

        # -------------------------
        # DISCHARGE CONDITION
        # -------------------------

        elif task == "discharge_condition":

            result = extract_discharge_condition(
                state.pdf_text
            )

            state.extracted_facts[
                "discharge_condition"
            ] = result

        # -------------------------
        # KEY FINDINGS
        # -------------------------

        elif task == "key_findings":

            result = extract_key_findings(
                state.pdf_text
            )

            state.extracted_facts[
                "key_findings"
            ] = result

        # -------------------------
        # MEDICATIONS
        # -------------------------

        elif task == "medications":

            result = extract_medications(
                state.pdf_text
            )

            state.extracted_facts[
                "medications"
            ] = result

        # -------------------------
        # MEDICATION RECONCILIATION
        # -------------------------

        elif task == "medication_reconciliation":

            result = reconcile_medications(
                state.extracted_facts
            )

            state.extracted_facts[
                "medication_reconciliation"
            ] = result

        # -------------------------
        # UNKNOWN TASK
        # -------------------------

        else:

            result = f"Unknown task: {task}"

        log_step(
            state.current_step,
            task,
            str(result)[:500]
        )

        print(
            "Result:",
            str(result)[:200]
        )

        state.current_step += 1

    print("\nAgent Finished")
    print(
        "Steps Used:",
        state.current_step
    )

    return state