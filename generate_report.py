# generate_report.py
import pandas as pd
import os
from datetime import datetime
import glob

def generate_daily_report():
    print("="*60)
    print("        DAILY ATTENDANCE SUMMARY REPORT")
    print("="*60)
    
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"📅 Date: {today}")
    print()
    
    # Find all subject attendance files
    subject_files = glob.glob("data/attendance/attendance_*.xlsx")
    
    if not subject_files:
        print("❌ No attendance files found!")
        return
    
    all_reports = []
    
    for file in subject_files:
        subject_name = os.path.basename(file).replace("attendance_", "").replace(".xlsx", "").title()
        
        try:
            df = pd.read_excel(file)
            # Filter today's records
            today_df = df[df['Date'] == today] if 'Date' in df.columns else pd.DataFrame()
            
            total = len(today_df)
            present = len(today_df[today_df['Status'] == 'Present']) if total > 0 else 0
            late = len(today_df[today_df['Status'] == 'Late']) if total > 0 else 0
            absent = 0  # You can calculate based on total students
            
            if total > 0:
                percentage = (present / total) * 100
            else:
                percentage = 0
            
            report = {
                'Subject': subject_name,
                'Total Students': total,
                'Present': present,
                'Late': late,
                'Absent': absent,
                'Attendance %': round(percentage, 2)
            }
            all_reports.append(report)
            
            print(f"📚 {subject_name.upper():15}")
            print(f"   Total Records: {total}")
            print(f"   Present: {present} | Late: {late}")
            print(f"   Attendance: {percentage:.1f}%")
            print(f"   File: {os.path.basename(file)}")
            print()
            
        except Exception as e:
            print(f"⚠️ Error reading {file}: {e}")
    
    # Save summary to Excel
    if all_reports:
        summary_df = pd.DataFrame(all_reports)
        summary_file = f"data/attendance/daily_report_{today}.xlsx"
        summary_df.to_excel(summary_file, index=False)
        
        print("="*60)
        print(f"📊 SUMMARY REPORT SAVED:")
        print(f"   📁 {summary_file}")
        print()
        print(summary_df.to_string(index=False))
        
        # Also save as CSV for easy viewing
        csv_file = f"data/attendance/daily_report_{today}.csv"
        summary_df.to_csv(csv_file, index=False)
        print(f"   📄 {csv_file}")
    
    print("="*60)
    print("✅ Report generation complete!")

if __name__ == "__main__":
    generate_daily_report()