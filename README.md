# Students Performance – Mini Data Analysis Project

This is a ready-to-run project that analyzes the **StudentsPerformance.csv** dataset using **Pandas** and **Matplotlib**.

## 📁 What’s inside
- `students_analysis.py` – main analysis script
- `requirements.txt` – dependencies
- `outputs/` – figures + summaries will be saved here after you run the script

## 📥 Prerequisites
- Python 3.8+
- The dataset file: **StudentsPerformance.csv** (from Kaggle: “Students Performance in Exams”)

## 🚀 How to run (Windows / macOS / Linux)
1. Place `StudentsPerformance.csv` in this folder (same level as `students_analysis.py`).
2. Open a terminal/cmd **in this folder**.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the analysis:
   ```bash
   python students_analysis.py
   ```
5. Open the `outputs` folder to see:
   - `avg_scores_by_gender.png`
   - `avg_scores_by_parent_edu.png`
   - `reading_vs_writing_scatter.png`
   - `math_score_distribution_by_gender.png`
   - `correlation_heatmap.png`
   - `eda_summary.txt`
   - `group_summary.csv`

## 📝 Notes
- The script is robust to minor filename differences. Keep the Kaggle CSV name as `StudentsPerformance.csv` for best results.
- You can attach these figures to your internship report and write observations (e.g., “Reading and writing are highly correlated”).

Good luck! ✨
