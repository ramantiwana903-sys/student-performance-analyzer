import os
import pandas as pd
import matplotlib.pyplot as plt

def create_sample_dataset(filename: str = "student_scores.csv"):
    """Generates a realistic raw dataset with missing values and duplicates for preprocessing."""
    raw_data = """Student_ID,Name,Department,Attendance_Pct,Study_Hours,Midterm_Score,Final_Score
101,Aarav,CSE,92,18,78,84
102,Simran,ECE,85,14,72,76
103,Rohan,CSE,60,6,45,50
104,Neha,IT,95,22,88,93
105,Kabir,ME,74,10,,64
106,Ananya,CSE,89,16,81,86
106,Ananya,CSE,89,16,81,86
107,Vikram,ECE,68,8,54,58
108,Priya,IT,91,20,85,90
109,Arjun,ME,80,12,67,71
110,Meera,CSE,,15,79,83
"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(raw_data.strip())
    print(f"[Info] Created raw dataset '{filename}'.")

def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans duplicates, handles missing values, and adds normalized & composite metrics."""
    # 1. Remove duplicate rows
    df = df.drop_duplicates().copy()

    # 2. Fill missing numeric values with column median
    df["Attendance_Pct"] = df["Attendance_Pct"].fillna(df["Attendance_Pct"].median())
    df["Midterm_Score"] = df["Midterm_Score"].fillna(df["Midterm_Score"].median())

    # 3. Feature Engineering: Calculate weighted Total Score
    df["Total_Score"] = (0.4 * df["Midterm_Score"] + 0.6 * df["Final_Score"]).round(2)

    # 4. Min-Max Normalization on Total_Score (0 to 1 scale)
    min_val = df["Total_Score"].min()
    max_val = df["Total_Score"].max()
    df["Normalized_Score"] = ((df["Total_Score"] - min_val) / (max_val - min_val)).round(3)

    return df

def generate_visualizations(df: pd.DataFrame, output_img: str = "performance_report.png"):
    """Creates a two-panel visual report and saves it as a PNG image."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Chart 1: Average Total Score by Department
    dept_avg = df.groupby("Department")["Total_Score"].mean().sort_values(ascending=False)
    dept_avg.plot(kind="bar", ax=axes[0], color="#2b7bba", edgecolor="black")
    axes[0].set_title("Average Total Score by Department")
    axes[0].set_ylabel("Average Score")
    axes[0].set_xlabel("Department")
    axes[0].tick_params(axis="x", rotation=0)

    # Chart 2: Study Hours vs. Total Score Scatter Plot
    axes[1].scatter(df["Study_Hours"], df["Total_Score"], color="#e06c38", s=80, edgecolor="black")
    axes[1].set_title("Study Hours vs. Total Score")
    axes[1].set_xlabel("Weekly Study Hours")
    axes[1].set_ylabel("Total Score")
    axes[1].grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(output_img, dpi=150)
    print(f"[Saved] Visual dashboard exported to '{output_img}'.")
    plt.show()

def main():
    csv_file = "student_scores.csv"
    if not os.path.exists(csv_file):
        create_sample_dataset(csv_file)

    raw_df = pd.read_csv(csv_file)
    print(f"\nRaw records loaded: {len(raw_df)} (Missing values: {raw_df.isna().sum().sum()})")

    clean_df = preprocess_data(raw_df)
    clean_df.to_csv("cleaned_student_scores.csv", index=False)

    print("\n--- Cleaned & Normalized Student Data ---")
    print(clean_df[["Name", "Department", "Study_Hours", "Total_Score", "Normalized_Score"]].to_string(index=False))

    print("\n--- Key Statistical Summary ---")
    print(clean_df[["Attendance_Pct", "Study_Hours", "Total_Score"]].describe().round(2))

    generate_visualizations(clean_df)

if __name__ == "__main__":
    main()