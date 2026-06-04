from pathlib import Path

from extraction.pdf_reader import read_pdf

from agent.state import AgentState
from agent.agent_loop import run_agent

from agent.tools import generate_flags
from agent.summary_generator import generate_summary


def main():

    text = read_pdf(
        "data/patient.pdf"
    )

    state = AgentState(
        pdf_text=text
    )

    state = run_agent(state)

    state.flags = generate_flags(
        state.extracted_facts
    )

    summary = generate_summary(
        {
            **state.extracted_facts,
            "flags": state.flags
        }
    )

    print("\n" + "=" * 50)
    print("EXTRACTED FACTS")
    print("=" * 50)

    for k, v in state.extracted_facts.items():

        print(f"\n{k.upper()}")
        print(v)

    print("\n" + "=" * 50)
    print("FLAGS")
    print("=" * 50)

    for flag in state.flags:
        print("-", flag)

    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)

    print(summary)

    # ----------------------------
    # SAVE OUTPUT FILES
    # ----------------------------

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    with open(
        output_dir / "extracted_facts.txt",
        "w",
        encoding="utf-8"
    ) as f:

        for key, value in state.extracted_facts.items():

            f.write(f"\n{key.upper()}\n")
            f.write(f"{value}\n")

    with open(
        output_dir / "discharge_summary.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(summary)

    print("\nFiles saved successfully:")
    print("output/extracted_facts.txt")
    print("output/discharge_summary.txt")


if __name__ == "__main__":
    main()