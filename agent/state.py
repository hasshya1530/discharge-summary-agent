from dataclasses import dataclass, field


@dataclass
class AgentState:

    pdf_text: str = ""

    extracted_facts: dict = field(default_factory=dict)

    flags: list = field(default_factory=list)

    current_step: int = 0

    max_steps: int = 20