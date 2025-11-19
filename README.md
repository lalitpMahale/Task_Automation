# CodeAlpha_Task_Automation

Automates a small real-life task using Python. This project implements the "Extract Email Addresses from a Text File" option.

## What it does
- Reads `input.txt`
- Extracts all email addresses using regular expressions
- Removes duplicates (case-insensitive) while preserving order
- Saves results to `output/emails_extracted.txt`
- Prints how many emails were found

## Requirements
- Python 3.8+

No external libraries are required.

## How to run
```bash
# 1) Navigate to the project directory
cd CodeAlpha_Task_Automation

# 2) (Optional) Edit input.txt with your content
# 3) Run the script
python automation.py
```

Example console output:
```
Found 3 email address(es). Saved to 'emails_extracted.txt'.
Output directory: <path-to-project>/CodeAlpha_Task_Automation/output
```

## Files
- `automation.py` — main script with functions and error handling
- `input.txt` — sample input text you can modify
- `output/` — generated results (created automatically if missing)
- `sample_output.txt` — example of expected console output

## Notes
- If `input.txt` is missing, the script will display a helpful message.
- Emails are extracted using a simple regex and written one per line.
