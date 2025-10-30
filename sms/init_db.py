import sqlite3
import pandas as pd

def create_database_from_excel(excel_file):
    # Read Excel
    df = pd.read_excel(excel_file)

    # Ensure your Excel has columns: roll_number, student_name, parent_name, student_phone, parent_phone
    required_columns = ['roll_number', 'student_name', 'parent_name', 'student_phone', 'parent_phone']
    if not all(col in df.columns for col in required_columns):
        print("❌ Excel file must have columns: roll_number, student_name, parent_name, student_phone, parent_phone")
        return

    # Connect to SQLite DB (or create)
    conn = sqlite3.connect('students.db')
    c = conn.cursor()

    # Create table
    c.execute('''CREATE TABLE IF NOT EXISTS students (
                    roll_number TEXT PRIMARY KEY,
                    student_name TEXT,
                    parent_name TEXT,
                    student_phone TEXT,
                    parent_phone TEXT
                 )''')

    # Insert data
    for _, row in df.iterrows():
        c.execute('INSERT OR REPLACE INTO students VALUES (?, ?, ?, ?, ?)',
                  (row['roll_number'], row['student_name'], row['parent_name'], row['student_phone'], row['parent_phone']))

    conn.commit()
    conn.close()
    print(f"✅ Database created and populated with {len(df)} student records.")

# Run the function
if __name__ == "__main__":
    create_database_from_excel("students.xlsx")  # replace with your Excel file path
