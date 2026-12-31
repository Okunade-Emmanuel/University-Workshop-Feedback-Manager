# University Workshop Feedback Manager

## Project overview
This Python project demonstrates string manipulation, text-file input and output, structured exception handling, and feedback analysis. It was prepared for a Unit 7 programming assignment.

## Learning objectives demonstrated
1. Clean and standardize text using `strip()`, `lower()`, `replace()`, `split()`, `join()`, and `title()`.
2. Write, read, and append text using Python file modes.
3. Handle `FileNotFoundError` and `PermissionError` with `try` and `except`, and run a `finally` block.
4. Count feedback entries containing the complete word `great` without case sensitivity and write a summary report.

## Files
- `feedback_manager.py` — complete Python source code.
- `feedback.txt` — four sample workshop feedback messages.
- `summary.txt` — output summary produced by the program.
- `screenshots/` — screenshots documenting the work in Google Colab.

## Run the program
Use Python 3. Open a terminal in this folder and run:

```bash
python feedback_manager.py
```

The script writes or updates `feedback.txt` and creates `summary.txt` in the current working directory.

## Expected summary
- Total Feedback: 4
- Mentions of 'Great': 3

## Note
The `PermissionError` handler is included in the program. The screenshots document the successful run and the missing-file test; a permission-denied condition was not artificially triggered.
