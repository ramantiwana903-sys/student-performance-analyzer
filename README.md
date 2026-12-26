# Student Performance & Data Preprocessing Analyzer

A Python data analysis pipeline built with **pandas** and **matplotlib** to clean raw student records, apply Min-Max normalization, and generate visual performance reports.

## Visual Dashboard
![Performance Report](performance_report.png)

## Features
- **Data Cleaning:** Removes duplicate entries and imputes missing attendance and exam values using column medians.
- **Feature Engineering & Normalization:** Computes weighted composite scores (`40% Midterm + 60% Final`) and scales results between `0` and `1` using Min-Max normalization.
- **Automated Reporting:** Exports a clean CSV dataset (`cleaned_student_scores.csv`) and a two-panel visual dashboard (`performance_report.png`).

## Tech Stack
- **Language:** Python 3
- **Libraries:** `pandas`, `matplotlib`

## How to Run
1. Clone or download this repository.
2. Run the script using `uv` (or standard Python with `pandas` and `matplotlib` installed):
   ```bash
   uv run --with pandas --with matplotlib student_analyzer.py
   ```
