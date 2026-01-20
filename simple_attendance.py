# simple_attendance.py - Direct attendance without training
# Add these lines after existing imports
from database import StudentDB
db = StudentDB()
import cv2
import pandas as pd
from datetime import datetime
import os

# Subjects configuration
SUBJECTS = {
    '1': 'Python',
    '2': 'DBMS', 
    '3': 'AI',
    '4': 'Maths',
    '5': 'English'
}

print("="*60)
print("           SIMPLE ATTENDANCE SYSTEM")
print("="*60)
print("🎥 Camera will open in 3 seconds...")
print("Press C to capture, M for manual, Q to quit")

import time
time.sleep(3)

# Open camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Camera error! Trying index 1...")
    cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("❌ No camera found!")
    exit()

print("✅ Camera connected!")

# Main attendance file (for compatibility)
main_att_file = "data/attendance/attendance.xlsx"
if os.path.exists(main_att_file):
    df_main = pd.read_excel(main_att_file)
else:
    df_main = pd.DataFrame(columns=['Student_ID', 'Name', 'Date', 'Time', 'Status', 'Verified', 'Late_Minutes'])

print(f"📊 Existing records: {len(df_main)}")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Flip for mirror
    frame = cv2.flip(frame, 1)
    
    # Add UI
    h, w = frame.shape[:2]
    cv2.rectangle(frame, (w//4, h//4), (3*w//4, 3*h//4), (0,255,0), 2)
    
    # Text instructions
    texts = [
        "ATTENDANCE SYSTEM",
        "C = Capture Photo",
        "M = Manual Entry",
        "Q = Quit"
    ]
    
    y = 30
    for text in texts:
        cv2.putText(frame, text, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
        y += 30
    
    cv2.imshow("Attendance - Press Q to quit", frame)
    
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('q'):
        break
    
    elif key == ord('c'):
        # Capture photo
        timestamp = datetime.now().strftime("%H%M%S")
        cv2.imwrite(f"data/attendance/capture_{timestamp}.jpg", frame)
        
        print(f"\n📸 Photo captured!")
        student_id = input("   Enter Student ID: ")
        
        if student_id:
            name = input("   Enter Name (or press Enter for auto): ")
            if not name:
                name = f"Student_{student_id}"
            
            # Database validation for capture mode too
            is_valid, msg = db.verify_student(student_id, name)
            if not is_valid:
                print(f"   ⚠️ {msg}")
                name = input("   Re-enter correct name: ") or name
            
            # Subject selection for capture mode
            print("\n   📚 SELECT SUBJECT:")
            for key, subject in SUBJECTS.items():
                print(f"      {key}. {subject}")
            
            subject_choice = input("   Enter subject number (1-5): ").strip()
            subject = SUBJECTS.get(subject_choice, 'General')
            print(f"   📝 Subject: {subject}")
            
            # Subject-specific file
            subject_file = subject.replace(" ", "_").lower()
            att_file = f"data/attendance/attendance_{subject_file}.xlsx"
            
            # Load or create subject attendance file
            if os.path.exists(att_file):
                df = pd.read_excel(att_file)
            else:
                df = pd.DataFrame(columns=['Student_ID', 'Name', 'Date', 'Time', 'Status', 'Subject', 'Late_Minutes', 'Verified'])
            
            # Add to attendance
            new_row = {
                'Student_ID': student_id,
                'Name': name,
                'Date': datetime.now().strftime("%Y-%m-%d"),
                'Time': datetime.now().strftime("%H:%M:%S"),
                'Status': 'Present',
                'Subject': subject,
                'Late_Minutes': 0,
                'Verified': 'Yes' if is_valid else 'No'
            }
            
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            df.to_excel(att_file, index=False)
            
            # Also update main file for compatibility
            df_main = pd.concat([df_main, pd.DataFrame([{
                'Student_ID': student_id,
                'Name': name,
                'Date': datetime.now().strftime("%Y-%m-%d"),
                'Time': datetime.now().strftime("%H:%M:%S"),
                'Status': 'Present',
                'Verified': 'Yes' if is_valid else 'No',
                'Late_Minutes': 0
            }])], ignore_index=True)
            df_main.to_excel(main_att_file, index=False)
            
            print(f"   ✅ {name} marked for {subject}")
            print(f"   📊 Saved to: {att_file}")
    
    elif key == ord('m'):
        # Manual entry with database validation
        print("\n" + "="*50)
        print("📝 MANUAL ENTRY (WITH DATABASE VERIFICATION)")
        print("="*50)
        
        student_id = input("   Student Roll No: ").strip()
        name = input("   Name: ").strip()
        
        if not student_id or not name:
            print("   ❌ Roll No and Name required!")
            continue
        
        # Database validation
        is_valid, msg = db.verify_student(student_id, name)
        
        if not is_valid:
            print(f"\n   ❌ VERIFICATION FAILED: {msg}")
            
            # Log failed attempt
            log_file = "data/failed_attempts.log"
            with open(log_file, "a") as f:
                f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')},{student_id},{name},{msg}\n")
            
            print(f"   📝 Logged to: {log_file}")
            print("   ⚠️ Attendance NOT marked.")
            continue
        
        # If valid, mark attendance
        print(f"\n   ✅ {msg}")
        
        # Subject selection
        print("\n   📚 SELECT SUBJECT:")
        for key, subject in SUBJECTS.items():
            print(f"      {key}. {subject}")
        
        subject_choice = input("   Enter subject number (1-5): ").strip()
        subject = SUBJECTS.get(subject_choice, 'General')
        
        print(f"   📝 Subject: {subject}")
        
        # Late Detection
        current_time = datetime.now().strftime("%H:%M:%S")
        entry_time = datetime.strptime(current_time, "%H:%M:%S").time()
        late_threshold = datetime.strptime("09:15:00", "%H:%M:%S").time()
        
        status = "Present"
        late_minutes = 0
        
        if entry_time > late_threshold:
            status = "Late"
            # Calculate late minutes
            delta = datetime.combine(datetime.today(), entry_time) - datetime.combine(datetime.today(), late_threshold)
            late_minutes = delta.seconds // 60
            print(f"   ⚠️ Late by {late_minutes} minutes")
        
        # Subject-specific file
        subject_file = subject.replace(" ", "_").lower()
        att_file = f"data/attendance/attendance_{subject_file}.xlsx"
        
        # Load or create subject attendance file
        if os.path.exists(att_file):
            df = pd.read_excel(att_file)
        else:
            df = pd.DataFrame(columns=['Student_ID', 'Name', 'Date', 'Time', 'Status', 'Subject', 'Late_Minutes', 'Verified'])
        
        # Add to attendance
        new_row = {
            'Student_ID': student_id,
            'Name': name,
            'Date': datetime.now().strftime("%Y-%m-%d"),
            'Time': current_time,
            'Status': status,
            'Subject': subject,
            'Late_Minutes': late_minutes,
            'Verified': 'Yes'
        }
        
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_excel(att_file, index=False)
        
        # Also update main file for compatibility
        df_main = pd.concat([df_main, pd.DataFrame([{
            'Student_ID': student_id,
            'Name': name,
            'Date': datetime.now().strftime("%Y-%m-%d"),
            'Time': current_time,
            'Status': status,
            'Verified': 'Yes',
            'Late_Minutes': late_minutes
        }])], ignore_index=True)
        df_main.to_excel(main_att_file, index=False)
        
        print(f"   ✅ {name} ({status}) marked for {subject}")
        print(f"   📊 Excel updated: {att_file}")
        print("="*50)

# Cleanup
cap.release()
cv2.destroyAllWindows()
# Auto-generate report on exit
print("\n📈 Generating daily report...")
try:
    from generate_report import generate_daily_report
    generate_daily_report()
except:
    print("⚠️ Report generation skipped")

print(f"\n📁 Main attendance: {main_att_file}")
print(f"📊 Total records: {len(df_main)}")
print("📚 Subject-wise files in: data/attendance/")
print("\n✅ Done!")