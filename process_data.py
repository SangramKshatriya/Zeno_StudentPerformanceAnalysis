import pandas as pd
import sqlite3
import subprocess

try:
    df = pd.read_csv('student_data.csv', sep=';')
    print("Data Loaded...")
except FileNotFoundError:
    print("Can't find this file, download it from kaggle")
    exit()
    
#SQL
conn = sqlite3.connect('student_performance.db')
cursor = conn.cursor()

# Table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS student_marks(
                   student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                   studytime INTEGER,
                   failures INTEGER,
                   absences INTEGER,
                   G1 INTEGER,
                   G2 INTEGER,
                   G3 INTEGER
               )
               ''')

#INSERTING DATA FROM DATAFRAME TO SQL
data_sql = df[['studytime','failures','absences','G1','G2','G3']]
data_sql.to_sql('student_marks', conn, if_exists='replace', index=False)
print("Data Loaded into sql database successfully")

#Data pocessing
query = """
    SELECT *,
    (G1 + G2 + G3)/3.0 as Average_Score
    FROM student_marks
    WHERE absences < 10
"""

processed_df = pd.read_sql(query, conn)

processed_df['Status'] = processed_df['G3'].apply(lambda x: 'Pass' if x>=10 else 'Fail')

# Export for R
processed_df.to_csv('clean_student_data.csv',index = False)
print("Processed Data Exported")


#trigger r script
print("launching R")
subprocess.run(["Rscript","visualize.R"], check=True)

print("Project Executeion complete...")

conn.close()