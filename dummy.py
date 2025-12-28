import pandas as pd
import sqlite3
import subprocess
import os

print("--- Starting Project ---")

# 1. SETUP & LOAD DATA
try:
    # FIX APPLIED: Removed sep=';'. Pandas now defaults to comma (',')
    df = pd.read_csv('student_data.csv') 
    print("✅ Raw data loaded successfully.")
    
    # DEBUG: Verify columns are correct
    print("Columns found:", df.columns.tolist())

except FileNotFoundError:
    print("❌ Error: 'student_data.csv' not found. Please check the folder.")
    exit()

# 2. SQL OPERATIONS
conn = sqlite3.connect('student_performance.db')
cursor = conn.cursor()

# Create table schema
cursor.execute('''
    CREATE TABLE IF NOT EXISTS student_marks (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        studytime INTEGER,
        failures INTEGER,
        absences INTEGER,
        G1 INTEGER,
        G2 INTEGER,
        G3 INTEGER
    )
''')

# 3. INSERT DATA TO SQL
try:
    # Selecting the columns based on your diagnosis output
    data_to_sql = df[['studytime', 'failures', 'absences', 'G1', 'G2', 'G3']]
    data_to_sql.to_sql('student_marks', conn, if_exists='replace', index=False)
    print("✅ Data loaded into SQL Database.")
except KeyError as e:
    print(f"❌ COLUMN ERROR: {e}")
    print("Double check column names in CSV match code exactly.")
    exit()

# 4. DATA PROCESSING (PYTHON LOGIC)
# Query the data back from SQL
query = """
    SELECT *, 
    (G1 + G2 + G3) / 3.0 as Average_Score 
    FROM student_marks 
    WHERE absences < 10
"""
processed_df = pd.read_sql(query, conn)

# Logic: Assign Pass/Fail
processed_df['Status'] = processed_df['G3'].apply(lambda x: 'Pass' if x >= 10 else 'Fail')
print("✅ Data processed and logic applied.")

# 5. EXPORT FOR R
processed_df.to_csv('clean_student_data.csv', index=False)
print("✅ Processed data exported to 'clean_student_data.csv'.")

# 6. TRIGGER R SCRIPT
# Checks if R script exists before running
if os.path.exists("visualize.R"):
    print("🚀 Launching R visualization script...")
    try:
        subprocess.run(["Rscript", "visualize.R"], check=True)
        print("✅ R Script executed successfully.")
    except Exception as e:
        print(f"⚠️ R Script failed to run. Check if R is installed. Error: {e}")
else:
    print("⚠️ 'visualize.R' not found. Skipping visualization step.")

conn.close()
print("--- Project Execution Complete ---")