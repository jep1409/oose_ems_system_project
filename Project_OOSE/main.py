from roles_and_hierarchy_module import RoleHierarchyManager
from shift_and_schedule_module import ShiftScheduleManager
from attendance_leave_module import AttendanceLeaveEmployee
from disciplinary_module import DisciplinarySecurityManager


def main():
    hr_manager = RoleHierarchyManager("HR-01", "Jeffrey", "jeffrey@siswa.unimas.my")
    shift_manager = ShiftScheduleManager("MGR-01", "Awang", "awang@siswa.unimas.my")
    emp_attendance = AttendanceLeaveEmployee("EMP-001", "Damia", "damia@siswa.unimas.my")
    security_manager = DisciplinarySecurityManager("MGR-02", "Syafirah", "syafirah@siswa.unims.my")

    while True:
        print("\n=======================================================")
        print("      EMPLOYEE & OPERATIONS MANAGEMENT SYSTEM          ")
        print("=======================================================")
        print("[1] Role & Hierarchy Management (HR Administrator)")
        print("[2] Shift & Schedule Management (Operations Manager)")
        print("[3] Attendance & Leave Request (Employee)")
        print("[4] Disciplinary & Security Management (Security Manager)")
        print("[0] Exit System")
        print("=======================================================")

        choice = input("Select module (0-4): ").strip()

        if choice == "1":
            hr_manager.display_menu()
        elif choice == "2":
            shift_manager.display_menu()
        elif choice == "3":
            emp_attendance.display_menu()
        elif choice == "4":
            security_manager.display_menu()
        elif choice == "0":
            print("Exiting Employee & Operations Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 0, 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()