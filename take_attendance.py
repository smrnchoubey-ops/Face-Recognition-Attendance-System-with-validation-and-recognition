# ==============================================
# TAKE ATTENDANCE SCRIPT
# Mark attendance using webcam
# ==============================================

import cv2
import pandas as pd
from datetime import datetime
import os
import time

print("📹 ATTENDANCE SYSTEM - WEBCAM MODE")
print("=" * 50)

def main():
    # Check if training data exists
    if not os.path.exists("data/encodings/training_data.pkl"):
        print("❌ No training data found!")
        print("Please run: python train_faces.py first")
        return
    
    # Initialize webcam
    print("\nInitializing webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Cannot access webcam!")
        print("Please check camera connection.")
        return
    
    print("✅ Webcam connected")
    print("\n🎮 CONTROLS:")
    print("  • Press 'C' to capture and mark attendance")
    print("  • Press 'M' for manual entry")
    print("  • Press 'Q' to quit")
    
    # Create/load attendance file
    attendance_file = "data/attendance/attendance.xlsx"
    if os.path.exists(attendance_file):
        df = pd.read_excel(attendance_file)
        print(f"\n📊 Existing records: {len(df)}")
    else:
        df = pd.DataFrame(columns=[
            "Student_ID", "Name", "Date", "Time", "Status"
        ])
        print("\n📁 Creating new attendance file")
    
    attendance_marked = 0
    
    while True:
        # Read frame from camera
        ret, frame = cap.read()
        if not ret:
            print("❌ Cannot read from camera")
            break
        
        # Display instructions on frame
        height, width = frame.shape[:2]
        
        # Draw face detection area
        cv2.rectangle(frame, 
                     (width//4, height//4), 
                     (3*width//4, 3*height//4), 
                     (0, 255, 0), 2)
        
        # Add text instructions
        instructions = [
            "FACIAL ATTENDANCE SYSTEM",
            "Press 'C' - Capture & Mark",
            "Press 'M' - Manual Entry", 
            "Press 'Q' - Quit"
        ]
        
        y_offset = 30
        for i, text in enumerate(instructions):
            cv2.putText(frame, text, (10, y_offset + i*30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Display frame
        cv2.imshow("Attendance System - Press Q to quit", frame)
        
        # Check for key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q') or key == 27:  # 'q' or ESC
            print("\n🛑 Exiting attendance system...")
            break
            
        elif key == ord('c'):  # Capture
            print("\n📸 Capturing image for attendance...")
            
            # Save captured image
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            capture_file = f"data/attendance/capture_{timestamp}.jpg"
            cv2.imwrite(capture_file, frame)
            
            # Simulate face recognition (for now)
            print("   ⚠️ Face recognition simulation")
            print("   In full version, face will be automatically recognized")
            
            # Manual entry fallback
            manual_entry(df, attendance_file)
            attendance_marked += 1
            
        elif key == ord('m'):  # Manual entry
            print("\n📝 Manual attendance entry")
            manual_entry(df, attendance_file)
            attendance_marked += 1
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 ATTENDANCE SESSION SUMMARY")
    print("=" * 50)
    print(f"  • Attendance marked: {attendance_marked}")
    print(f"  • Total records: {len(df)}")
    print(f"  • File saved: {attendance_file}")
    
    if attendance_marked > 0:
        print("\n✅ Attendance successfully recorded!")
    else:
        print("\nℹ️ No attendance was marked")

def manual_entry(df, attendance_file):
    """Manual attendance entry"""
    try:
        student_id = input("   Enter Student ID: ").strip()
        
        if not student_id:
            print("   ⚠️ Skipped - No ID entered")
            return
        
        name = input("   Enter Student Name: ").strip()
        if not name:
            name = f"Student_{student_id}"
        
        current_time = datetime.now()
        
        new_record = {
            "Student_ID": student_id,
            "Name": name,
            "Date": current_time.strftime("%Y-%m-%d"),
            "Time": current_time.strftime("%H:%M:%S"),
            "Status": "Present"
        }
        
        # Add to dataframe
        df = pd.concat([df, pd.DataFrame([new_record])], ignore_index=True)
        
        # Save to file
        df.to_excel(attendance_file, index=False)
        
        print(f"   ✅ Marked: {name} ({student_id})")
        print(f"   📅 Time: {new_record['Time']}")
        
    except Exception as e:
        print(f"   ❌ Error: {e}")

if __name__ == "__main__":
    main()
