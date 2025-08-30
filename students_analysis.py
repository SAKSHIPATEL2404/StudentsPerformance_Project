#!/usr/bin/env python3
"""
Students Performance Analysis
---------------------------------
Place `StudentsPerformance.csv` in the same folder as this script,
then run:

    pip install -r requirements.txt
    python students_analysis.py

Outputs (saved in ./outputs):
- avg_scores_by_gender.png
- avg_scores_by_parent_edu.png
- reading_vs_writing_scatter.png
- math_score_distribution_by_gender.png
- correlation_heatmap.png
- eda_summary.txt
- group_summary.csv
"""

import os
import sys
import pandas as pd
import matplotlib.pyplot as plt

DATA_CANDIDATES = [
    "StudentsPerformance.csv",     # Kaggle canonical
    "studentsperformance.csv",
    "Students_Performance.csv",
    "students_performance.csv",
]

OUT_DIR = "outputs"


def find_data_file():
    for name in DATA_CANDIDATES:
        if os.path.exists(name):
            return name
    return None


def clean_columns(df):
    # convert to snake_case for easier access
    mapping = {c: c.strip().lower().replace(" ", "_") for c in df.columns}
    return df.rename(columns=mapping)


def main():
    if not os.path.exists(OUT_DIR):
        os.makedirs(OUT_DIR, exist_ok=True)

    path = find_data_file()
    if path is None:
        print("\n[ERROR] Couldn't find the dataset in the current folder.")
        print("Make sure the CSV file is here and named 'StudentsPerformance.csv'.")
        print("Current folder:", os.getcwd())
        sys.exit(1)

    print(f"[INFO] Loading: {path}")
    df = pd.read_csv(path)
    df = clean_columns(df)

    # Expect the classic Kaggle columns:
    # gender, race/ethnicity, parental level of education, lunch, test preparation course, math score, reading score, writing score
    # After cleaning -> math_score, reading_score, writing_score, parental_level_of_education
    expected = ["math_score", "reading_score", "writing_score"]
    for col in expected:
        if col not in df.columns:
            raise ValueError(f"Expected column '{col}' not found. Found columns: {list(df.columns)}")

    # ---------- EDA summary ----------
    eda_lines = []
    eda_lines.append("=== BASIC INFO ===")
    eda_lines.append(f"Rows: {len(df)}")
    eda_lines.append(f"Columns: {len(df.columns)}")
    eda_lines.append("\n=== NULL COUNTS ===")
    eda_lines.append(df.isnull().sum().to_string())
    eda_lines.append("\n=== DESCRIPTIVE STATS (scores) ===")
    eda_lines.append(df[expected].describe().to_string())

    # Save EDA summary
    with open(os.path.join(OUT_DIR, "eda_summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(eda_lines))
    print("[OK] Saved EDA summary -> outputs/eda_summary.txt")

    # ---------- Group summaries ----------
    by_gender = df.groupby("gender")[expected].mean().round(2) if "gender" in df.columns else pd.DataFrame()
    by_parent_edu = df.groupby("parental_level_of_education")[expected].mean().round(2) if "parental_level_of_education" in df.columns else pd.DataFrame()

    # Save CSV
    with open(os.path.join(OUT_DIR, "group_summary.csv"), "w", encoding="utf-8") as f:
        if not by_gender.empty:
            f.write("Average scores by gender\n")
            by_gender.to_csv(f)
            f.write("\n")
        if not by_parent_edu.empty:
            f.write("Average scores by parental level of education\n")
            by_parent_edu.to_csv(f)
    print("[OK] Saved group summaries -> outputs/group_summary.csv")

    # ---------- Plots (matplotlib only, one per figure) ----------

    # 1) Bar chart: average math/reading/writing by gender
    if not by_gender.empty:
        plt.figure(figsize=(8, 5))
        by_gender.plot(kind="bar")
        plt.title("Average Scores by Gender")
        plt.xlabel("Gender")
        plt.ylabel("Average Score")
        plt.legend(title="Subject", loc="best")
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, "avg_scores_by_gender.png"))
        plt.close()
        print("[OK] Saved plot -> outputs/avg_scores_by_gender.png")

    # 2) Bar chart: average scores by parental education
    if not by_parent_edu.empty:
        plt.figure(figsize=(10, 5))
        by_parent_edu.plot(kind="bar")
        plt.title("Average Scores by Parental Level of Education")
        plt.xlabel("Parental Level of Education")
        plt.ylabel("Average Score")
        plt.xticks(rotation=30, ha="right")
        plt.legend(title="Subject", loc="best")
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, "avg_scores_by_parent_edu.png"))
        plt.close()
        print("[OK] Saved plot -> outputs/avg_scores_by_parent_edu.png")

    # 3) Scatter: reading vs writing
    plt.figure(figsize=(6, 6))
    plt.scatter(df["reading_score"], df["writing_score"])
    plt.title("Reading vs Writing Scores")
    plt.xlabel("Reading Score")
    plt.ylabel("Writing Score")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "reading_vs_writing_scatter.png"))
    plt.close()
    print("[OK] Saved plot -> outputs/reading_vs_writing_scatter.png")

    # 4) Boxplot: math score distribution by gender (if gender exists)
    if "gender" in df.columns:
        plt.figure(figsize=(8, 5))
        # create data groups for boxplot
        groups = [g["math_score"].values for _, g in df.groupby("gender")]
        labels = [str(k) for k in df["gender"].unique()]
        plt.boxplot(groups, labels=labels, showmeans=True)
        plt.title("Math Score Distribution by Gender")
        plt.xlabel("Gender")
        plt.ylabel("Math Score")
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, "math_score_distribution_by_gender.png"))
        plt.close()
        print("[OK] Saved plot -> outputs/math_score_distribution_by_gender.png")

    # 5) Correlation heatmap (matplotlib imshow)
    corr = df[expected].corr()
    plt.figure(figsize=(5, 4))
    im = plt.imshow(corr, interpolation="nearest")
    plt.title("Correlation Heatmap (Scores)")
    plt.colorbar(im, fraction=0.046, pad=0.04)
    plt.xticks(range(len(expected)), expected, rotation=45, ha="right")
    plt.yticks(range(len(expected)), expected)
    # annotate
    for i in range(len(expected)):
        for j in range(len(expected)):
            val = corr.iloc[i, j]
            plt.text(j, i, f"{val:.2f}", ha="center", va="center")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "correlation_heatmap.png"))
    plt.close()
    print("[OK] Saved plot -> outputs/correlation_heatmap.png")

    print("\nAll done! Check the 'outputs' folder for figures and summaries.\n")


if __name__ == "__main__":
    main()
