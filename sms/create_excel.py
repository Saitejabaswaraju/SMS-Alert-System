import pandas as pd
from faker import Faker

def create_students_excel(filename="students.xlsx", num_students=2000):
    fake = Faker()
    
    data = []
    for i in range(1, num_students + 1):
        roll_number = f"R{i:04d}"  # R0001, R0002, ...
        student_name = fake.first_name() + " " + fake.last_name()
        parent_name = fake.first_name() + " " + fake.last_name()
        student_phone = fake.msisdn()[:10]  # ensure 10 digits
        parent_phone = fake.msisdn()[:10]
        data.append([roll_number, student_name, parent_name, student_phone, parent_phone])
    
    df = pd.DataFrame(data, columns=["roll_number", "student_name", "parent_name", "student_phone", "parent_phone"])
    df.to_excel(filename, index=False)
    print(f"✅ {num_students} student records saved to {filename}")

if __name__ == "__main__":
    create_students_excel()
