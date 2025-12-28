# 🎓 Student Performance Analysis Pipeline

## 📌 Project Overview
This project acts as an **Automated Data Pipeline** that analyzes factors influencing student success. It integrates **SQL** for storage, **Python** for data processing, and **R** for statistical visualization.

**Key Findings:**
* High absenteeism has a direct negative correlation with final grades.
* Students studying >5 hours weekly consistently achieve higher average scores.

## 🛠️ Tech Stack
* **Python:** Pandas, SQLite3 (Data Engineering & Logic)
* **SQL:** Database Management & Querying
* **R:** ggplot2, dplyr (Advanced Visualization)

## ⚙️ Architecture
1.  **ETL Process:** Python extracts raw CSV data and loads it into a SQL Database (`student_performance.db`).
2.  **Logic Layer:** Python fetches data via SQL, calculates pass/fail status, and filters for specific criteria.
3.  **Visualization:** Python automatically triggers an R script to generate report images.

## 📊 Results
### 1. Impact of Absences on Grades
![Absence Graph](report_absences_vs_grades.png)

### 2. Study Time vs Average Score
![Study Time Graph](report_studytime_impact.png)

## 🚀 How to Run
1.  **Prerequisites:** Install Python (`pandas`) and R (`ggplot2`).
2.  **Run:**
    ```bash
    python process_data.py
    ```
    *This will create the database, process data, and generate the graphs automatically.*