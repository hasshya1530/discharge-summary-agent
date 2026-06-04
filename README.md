# Agentic AI for Discharge Summary Generation

## Overview

This project implements an agentic AI system that processes raw clinical PDF documents and generates a structured discharge summary draft for clinician review.

The system is designed with a strict no-fabrication policy. Any information that cannot be reliably extracted from source documents is explicitly marked as MISSING and surfaced for clinician review.

## Architecture

The system follows an agentic workflow:

1. PDF Ingestion
2. OCR Text Extraction
3. Agent Planning
4. Tool Execution
5. State Update
6. Re-Planning
7. Summary Generation
8. Clinician Review Flags

## Agent Loop

The agent maintains a state object and repeatedly:

* Creates a plan
* Selects the next missing section
* Executes the appropriate extraction tool
* Updates state
* Re-plans

A maximum step limit prevents infinite execution.

## Extracted Sections

The system extracts:

* Demographics
* Admission Date
* Discharge Date
* Diagnoses
* Hospital Course
* Procedures
* Allergies
* Pending Results
* Follow-up Instructions
* Discharge Condition
* Medications
* Medication Reconciliation
* Key Findings

## Safety Guardrails

The system never invents clinical facts.

When information is unavailable:

* Value is marked as MISSING
* Clinician review flags are generated

Pending laboratory results are surfaced explicitly.

## Medication Reconciliation

The system identifies discharge medications and creates reconciliation notes when admission medication information is unavailable.

## Observability

Every agent step is logged with:

* Current plan
* Selected action
* Tool result
* State update

This provides a transparent execution trace.

## Limitations

* OCR quality affects extraction accuracy.
* Medication reconciliation is limited when admission medications are unavailable.
* Structured extraction currently relies on rule-based methods.
* Conflict detection between multiple notes can be improved.

## Future Improvements

* LLM-assisted extraction
* Conflict detection engine
* Drug interaction checking
* Multi-patient batch processing
* Learning from clinician edits
