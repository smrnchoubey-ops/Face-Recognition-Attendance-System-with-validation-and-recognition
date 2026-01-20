# database.py
import pandas as pd
import os

class StudentDB:
    def __init__(self, db_path="data/students_database.csv"):
        self.db_path = db_path
        if os.path.exists(db_path):
            self.df = pd.read_csv(db_path)
            print(f"✅ Loaded database with {len(self.df)} students")
        else:
            self.df = pd.DataFrame(columns=["RollNo", "Name", "Email", "PhotoPath", "Subjects"])
            print("⚠️ Database not found. Creating empty one.")
    
    def verify_student(self, roll_no, entered_name):
        """Check if student exists and name matches"""
        try:
            roll_no = int(roll_no)
        except:
            return False, "Invalid roll number"
        
        student = self.df[self.df["RollNo"] == roll_no]
        if student.empty:
            return False, "Roll number not registered"
        
        actual_name = student["Name"].values[0]
        if actual_name.lower() != entered_name.lower().strip():
            return False, f"Name mismatch! Registered: {actual_name}"
        
        return True, f"Verified: {actual_name}"
    
    def get_student_info(self, roll_no):
        """Get all details of a student"""
        student = self.df[self.df["RollNo"] == int(roll_no)]
        return student.to_dict('records')[0] if not student.empty else None

# Quick test
if __name__ == "__main__":
    db = StudentDB()
    print(db.verify_student(202301, "Rahul"))