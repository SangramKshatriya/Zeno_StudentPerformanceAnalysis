import pandas as pd

# Define the file name you are trying to read
filename = 'student_data.csv' 

print(f"--- DIAGNOSING: {filename} ---")

try:
    # 1. READ RAW LINES
    # This shows us exactly what the text inside the file looks like
    print("\n[1] RAW FILE CONTENT (First 3 lines):")
    with open(filename, 'r') as f:
        for i in range(3):
            print(f.readline().strip())
    
    # 2. TRY LOADING WITH SEMICOLON
    print("\n[2] TESTING SEMICOLON SEPARATOR:")
    df = pd.read_csv(filename, sep=';')
    print(f"   Columns Detected: {len(df.columns)}")
    print(f"   Column Names: {df.columns.tolist()}")

    # 3. TRY LOADING WITH COMMA
    print("\n[3] TESTING COMMA SEPARATOR:")
    df_comma = pd.read_csv(filename, sep=',')
    print(f"   Columns Detected: {len(df_comma.columns)}")
    print(f"   Column Names: {df_comma.columns.tolist()}")

except FileNotFoundError:
    print(f"❌ ERROR: The file '{filename}' was not found in this folder.")
    print("   Please check the spelling or move the CSV file here.")

print("\n--- DIAGNOSIS COMPLETE ---")