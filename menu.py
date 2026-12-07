from roles_and_hierarchy_module import RoleHierarchyManager
from shift_and_schedule_module import ShiftScheduleManager
from attendance_and_leave_module import AttendanceLeaveEmployee
from disciplinary_and_security_module import DisciplinarySecurityManager

# Login Credentials (Document these in the Report!)
CREDENTIALS = {
    "hr01": ("hr123", "HR"),
    "mgr01": ("mgr123", "Manager"),
    "emp01": ("emp123", "Employee")
}

def main():
    # Instantiate all 4 module objects (plus sample records = 6+ instantiated objects)
    role_module = RoleHierarchyManager("HR-01", "Ammar Safwan", "ammar@unimas.my")
    shift_module = ShiftScheduleManager("MGR-01", "Jeffrey Anak Lucy", "jeffrey@unimas.my")
    attendance_module = AttendanceLeaveEmployee("EMP-1001", "Nurnajla Damia", "najla@unimas.my")
    disciplinary_module = DisciplinarySecurityManager("MGR-02", "Nur Syafirah", "syafirah@unimas.my")

    # Pre-load initial sample data for demonstration
    shift_module.assignShift("EMP-1001", "Cook", "Morning", "2026-12-08")
    disciplinary_module.logDisciplinaryIncident("INC-1001", "EMP-1002", "Verbal")

    while True:
        print("\n==========================================")
        print("  EMPLOYEE MANAGEMENT SYSTEM (EMS) LOGIN  ")
        print("==========================================")
        username = input("Enter Username (or 'exit' to quit): ").strip().lower()

        if username == "exit":
            print("Exiting EMS. Goodbye!")
            break

        password = input("Enter Password: ").strip()

        if username not in CREDENTIALS or CREDENTIALS[username][0] != password:
            print("[ERROR] Invalid Username or Password.")
            continue

        user_role = CREDENTIALS[username][1]

        # Polymorphic routing to each module's overridden display_menu()
        if user_role == "HR":
            role_module.display_menu()

        elif user_role == "Manager":
            while True:
                print("\n--- MANAGER PORTAL ---")
                print("[1] Shift & Schedule Management")
                print("[2] Disciplinary & Security Management")
                print("[0] Logout")
                choice = input("Select module: ").strip()

                if choice == "1":
                    shift_module.display_menu()
                elif choice == "2":
                    disciplinary_module.display_menu()
                elif choice == "0":
                    break
                else:
                    print("Invalid choice. Please enter 0, 1, or 2.")

        elif user_role == "Employee":
            attendance_module.display_menu()

if __name__ == "__main__":
    main()