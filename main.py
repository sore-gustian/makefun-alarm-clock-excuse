"""Write the alarm clock excuse entry."""

import os

ENTRY = (
    "Sorry — I set myself for 7:00, snoozed myself twice for nine minutes "
    "each, and woke at 7:42 feeling as guilty as you look, so blame me, "
    "not Monday."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
