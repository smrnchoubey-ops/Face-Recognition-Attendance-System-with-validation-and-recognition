# ==============================================
# FACE RECOGNITION ATTENDANCE SYSTEM
# Python 3.14.2 Version
# ==============================================

import os
import sys

def main():
    print("=" * 60)
    print("       FACE RECOGNITION ATTENDANCE SYSTEM")
    print("               Python 3.14.2 Version")
    print("=" * 60)
    
    print(f"\nPython Version: {sys.version.split()[0]}")
    print(f"Current Directory: {os.getcwd()}")
    
    # Check installed packages
    print("\n" + "-" * 60)
    print("CHECKING INSTALLED PACKAGES")
    print("-" * 60)
    
    packages = [
        ("OpenCV", "cv2"),
        ("NumPy", "numpy"),
        ("Pandas", "pandas"),
        ("OpenPyXL", "openpyxl"),
        ("Pillow", "PIL"),
    ]
    
    for pkg_name, import_name in packages:
        try:
            if import_name == "PIL":
                from PIL import Image
                version = Image.__version__
            else:
                module = __import__(import_name)
                version = module.__version__
            print(f"✓ {pkg_name}: {version}")
        except ImportError:
            print(f"✗ {pkg_name}: NOT INSTALLED")
    
    # Create project folders
    print("\n" + "-" * 60)
    print("CREATING PROJECT STRUCTURE")
    print("-" * 60)
    
    folders = [
        "data",
        "data/known_faces",
        "data/attendance",
        "data/encodings"
    ]
    
    for folder in folders:
        try:
            os.makedirs(folder, exist_ok=True)
            print(f"✓ Created: {folder}")
        except Exception as e:
            print(f"✗ Failed to create {folder}: {e}")
    
    # Create sample files
    print("\n" + "-" * 60)
    print("CREATING SAMPLE DATA")
    print("-" * 60)
    
    try:
        import pandas as pd
        from datetime import datetime
        
        # Sample students data
        students_data = {
            "Student_ID": ["2023001", "2023002", "2023003"],
            "Name": ["Rahul Sharma", "Priya Patel", "Amit Kumar"],
            "Course": ["CS", "EC", "ME"],
            "Email": ["rahul@example.com", "priya@example.com", "amit@example.com"]
        }
        
        df_students = pd.DataFrame(students_data)
        df_students.to_csv("data/students.csv", index=False)
        print(f"✓ Students database: {len(df_students)} records")
        
        # Sample attendance
        attendance_data = {
            "Student_ID": ["2023001", "2023002"],
            "Name": ["Rahul Sharma", "Priya Patel"],
            "Date": [datetime.now().strftime("%Y-%m-%d")] * 2,
            "Time": ["09:30:00", "09:35:00"],
            "Status": ["Present", "Present"]
        }
        
        df_attendance = pd.DataFrame(attendance_data)
        df_attendance.to_excel("data/attendance/attendance.xlsx", index=False)
        print(f"✓ Attendance file: {len(df_attendance)} records")
        
    except Exception as e:
        print(f"✗ Error creating sample data: {e}")
    
    # Final summary
    print("\n" + "=" * 60)
    print("✅ SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    print("\n📂 PROJECT LOCATION:")
    print(f"   {os.getcwd()}")
    
    print("\n📁 FOLDERS CREATED:")
    for folder in folders:
        if os.path.exists(folder):
            print(f"   • {folder}/")
    
    print("\n📄 FILES CREATED:")
    if os.path.exists("data/students.csv"):
        print("   • data/students.csv")
    if os.path.exists("data/attendance/attendance.xlsx"):
        print("   • data/attendance/attendance.xlsx")
    
    print("\n🎯 NEXT STEPS:")
    print("   1. Add student photos to 'data/known_faces/' folder")
    print("   2. Photo naming: Name_ID.jpg (e.g., Rahul_2023001.jpg)")
    print("   3. Run: python train_faces.py")
    print("   4. Run: python take_attendance.py")
    
    print("\n💡 TIPS:")
    print("   • Use clear face photos with good lighting")
    print("   • Face should be directly looking at camera")
    print("   • Save photos as .jpg format")
    
    print("\n" + "=" * 60)
    
    # Wait for user input
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
