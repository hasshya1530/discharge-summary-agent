from datetime import datetime


def log_step(step, action, result):

    with open(
        "output/traces/trace.txt",
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            f"\n{'='*50}\n"
            f"STEP {step}\n"
            f"ACTION: {action}\n"
            f"RESULT: {result}\n"
            f"TIME: {datetime.now()}\n"
        )