import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime
import os


class AttendanceManager:
    """Phase 6: Attendance Storage in Excel (AI Phase 4)"""
    
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.attendance_dir = os.path.join(data_dir, "attendance")
        os.makedirs(self.attendance_dir, exist_ok=True)
    
    def get_attendance_file(self, department, semester):
        """Get or create attendance Excel file"""
        filename = f"{department}_{semester}_attendance.xlsx"
        filepath = os.path.join(self.attendance_dir, filename)
        return filepath
    
    def create_attendance_file(self, department, semester):
        """Create new attendance Excel file"""
        filepath = self.get_attendance_file(department, semester)
        
        if os.path.exists(filepath):
            return filepath
        
        try:
            # Create workbook
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Attendance"
            
            # Set column widths
            ws.column_dimensions['A'].width = 12
            ws.column_dimensions['B'].width = 12
            ws.column_dimensions['C'].width = 15
            ws.column_dimensions['D'].width = 25
            ws.column_dimensions['E'].width = 15
            ws.column_dimensions['F'].width = 10
            
            # Header style
            header_font = Font(bold=True, color="FFFFFF", size=12)
            header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            
            # Add headers
            headers = ["Date", "Time", "Student ID", "Student Name", "Department", "Status"]
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col)
                cell.value = header
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
            
            # Save
            wb.save(filepath)
            return filepath
        
        except Exception as e:
            print(f"Error creating attendance file: {str(e)}")
            return None
    
    def mark_attendance(self, department, semester, recognized_students, confidence_threshold=60):
        """
        Mark attendance for recognized students
        
        Args:
            department: Department name
            semester: Semester name
            recognized_students: Dictionary {student_info: confidence}
            confidence_threshold: Minimum confidence to mark attendance
        
        Returns:
            (success, message)
        """
        try:
            # Create file if not exists
            filepath = self.get_attendance_file(department, semester)
            if not os.path.exists(filepath):
                self.create_attendance_file(department, semester)
            
            # Load workbook
            wb = openpyxl.load_workbook(filepath)
            ws = wb.active
            
            # Get current date and time
            now = datetime.now()
            date_str = now.strftime("%Y-%m-%d")
            time_str = now.strftime("%H:%M:%S")
            
            # Get last row
            last_row = ws.max_row + 1
            
            # Cell style
            border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            center_alignment = Alignment(horizontal="center", vertical="center")
            
            marked_count = 0
            
            # Add attendance for recognized students
            for student_info, confidence in recognized_students.items():
                if confidence >= confidence_threshold:
                    # Check if already marked today
                    already_marked = False
                    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
                        if (row[0].value == date_str and
                            row[2].value == student_info.split('_')[0]):  # Check Student ID
                            already_marked = True
                            break
                    
                    if not already_marked:
                        # Parse student info
                        parts = student_info.split('_')
                        student_id = parts[0] if len(parts) > 0 else "N/A"
                        student_name = '_'.join(parts[1:]) if len(parts) > 1 else "N/A"
                        
                        # Add row
                        ws.cell(row=last_row, column=1).value = date_str
                        ws.cell(row=last_row, column=2).value = time_str
                        ws.cell(row=last_row, column=3).value = student_id
                        ws.cell(row=last_row, column=4).value = student_name
                        ws.cell(row=last_row, column=5).value = department
                        ws.cell(row=last_row, column=6).value = "Present"
                        
                        # Apply style
                        for col in range(1, 7):
                            cell = ws.cell(row=last_row, column=col)
                            cell.border = border
                            if col == 1:
                                cell.alignment = center_alignment
                            if col == 6:
                                cell.alignment = center_alignment
                                if "Present" in str(cell.value):
                                    cell.fill = PatternFill(
                                        start_color="C6EFCE",
                                        end_color="C6EFCE",
                                        fill_type="solid"
                                    )
                        
                        last_row += 1
                        marked_count += 1
            
            # Save workbook
            wb.save(filepath)
            
            return True, f"Attendance marked for {marked_count} students"
        
        except Exception as e:
            return False, f"Error marking attendance: {str(e)}"
    
    def get_attendance_summary(self, department, semester):
        """Get attendance summary"""
        filepath = self.get_attendance_file(department, semester)
        
        if not os.path.exists(filepath):
            return None, "Attendance file not found"
        
        try:
            wb = openpyxl.load_workbook(filepath)
            ws = wb.active
            
            total_records = ws.max_row - 1
            
            # Count by student
            student_count = {}
            for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
                student_id = row[2].value
                if student_id:
                    student_count[student_id] = student_count.get(student_id, 0) + 1
            
            return {
                'total_records': total_records,
                'unique_students': len(student_count),
                'student_count': student_count
            }, "Summary retrieved"
        
        except Exception as e:
            return None, f"Error: {str(e)}"
    
    def export_attendance_report(self, department, semester, output_file=None):
        """Export attendance report"""
        filepath = self.get_attendance_file(department, semester)
        
        if not os.path.exists(filepath):
            return False, "Attendance file not found"
        
        if output_file is None:
            output_file = os.path.join(
                self.attendance_dir,
                f"{department}_{semester}_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            )
        
        try:
            # Copy file
            import shutil
            shutil.copy(filepath, output_file)
            return True, f"Report exported to {output_file}"
        
        except Exception as e:
            return False, f"Error exporting report: {str(e)}"


if __name__ == "__main__":
    manager = AttendanceManager()
    
    # Create file
    manager.create_attendance_file("CSE", "Sem1")
    
    # Mark attendance
    recognized = {
        "101_John_Doe": 85,
        "102_Jane_Smith": 90
    }
    
    success, msg = manager.mark_attendance("CSE", "Sem1", recognized)
    print(msg)
