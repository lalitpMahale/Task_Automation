"""
Project: CodeAlpha Task Automation
Author: Lalit Mahale
Internship: CodeAlpha Python Programming
Description: Automates a small real-life task (email extraction).
"""

import re
from pathlib import Path


EMAIL_REGEX = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def extract_emails_from_text(text: str) -> list[str]:
    """Return a de-duplicated, order-preserved list of emails found in the text."""
    matches = EMAIL_REGEX.findall(text)
    # Deduplicate while preserving order
    unique_ordered = list(dict.fromkeys(m.lower() for m in matches))
    return unique_ordered


def read_text_file(file_path: Path) -> str:
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")
    return file_path.read_text(encoding="utf-8", errors="ignore")


def write_emails_to_file(emails: list[str], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(emails) + ("\n" if emails else ""), encoding="utf-8")


def main() -> None:
    project_root = Path(__file__).parent
    input_path = project_root / "input.txt"
    output_path = project_root / "output" / "emails_extracted.txt"

    print("Starting email extraction...")
    print(f"Reading from: {input_path}")

    try:
        text = read_text_file(input_path)
    except FileNotFoundError as exc:
        print(str(exc))
        print("Create an 'input.txt' file in the project directory and try again.")
        return

    emails = extract_emails_from_text(text)
    write_emails_to_file(emails, output_path)

    print(f"Found {len(emails)} email address(es). Saved to '{output_path.name}'.")
    print(f"Output directory: {output_path.parent}")


if __name__ == "__main__":
    main()


