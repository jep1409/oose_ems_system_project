from user import User


class HRAdministrator(User):
    def __init__(self, userID, name, email, adminLevel="Full"):
        super().__init__(userID, name, email)
        self.__adminLevel = adminLevel

    def get_adminLevel(self):
        return self.__adminLevel

    def display_menu(self):
        print("HR ADMINISTRATOR MENU")


class RoleAssignment:
    def __init__(self, employeeID, employeeName, role, department, supervisorID):
        self._employeeID = employeeID
        self._employeeName = employeeName
        self._role = role
        self._department = department
        self._supervisorID = supervisorID

    # Getters
    def get_employeeID(self):
        return self._employeeID

    def get_employeeName(self):
        return self._employeeName

    def get_role(self):
        return self._role

    def get_department(self):
        return self._department

    # Setters
    def set_role(self, role):
        self._role = role

    def set_department(self, department):
        self._department = department

    def set_supervisorID(self, supervisorID):
        self._supervisorID = supervisorID


class RoleHierarchyManager(HRAdministrator):
    def __init__(self, userID, name, email, adminLevel="Full"):
        super().__init__(userID, name, email, adminLevel)
        self._assignments = []
        self._validRoles = ["Cook", "Manager", "Attendant", "Mechanic"]
        self._validDepartments = ["Food Service", "Maintenance", "Administration"]
        self._lastAction = "None"

    # ADD ROLE & HIERARCHY
    def assignRole(self, employeeID, employeeName, role, department, supervisorID="None"):
        if role not in self._validRoles:
            print("Error: Invalid role. Must be Cook, Manager, Attendant, or Mechanic.")
            return

        if department not in self._validDepartments:
            print("Error: Invalid department.")
            return

        new_record = RoleAssignment(employeeID, employeeName, role, department, supervisorID)
        self._assignments.append(new_record)
        self._lastAction = "Assigned " + employeeID
        print("Assigned " + employeeID + " (" + employeeName + ") as " + role + " in " + department + " successfully.")

    # MODIFY ROLE / SUPERVISOR
    def modifyRole(self, employeeID, newRole, newSupervisorID):
        for r in self._assignments:
            if r.get_employeeID() == employeeID:
                r.set_role(newRole)
                r.set_supervisorID(newSupervisorID)
                self._lastAction = "Modified " + employeeID
                print("Updated " + employeeID + " to role " + newRole + " (Supervisor: " + newSupervisorID + ").")
                return

        print("Error: Employee ID " + employeeID + " not found.")

    # DELETE ROLE ASSIGNMENT
    def deleteRole(self, employeeID):
        for r in self._assignments:
            if r.get_employeeID() == employeeID:
                self._assignments.remove(r)
                self._lastAction = "Deleted " + employeeID
                print("Deleted role assignment for " + employeeID + " successfully.")
                return

        print("Error: Employee ID " + employeeID + " not found.")

    # VIEW ROLE & HIERARCHY
    def viewHierarchy(self, employeeID=None):
        print("\n--- ROLE & HIERARCHY LIST ---")

        records = [
            r for r in self._assignments
            if employeeID is None or r.get_employeeID() == employeeID
        ]

        if not records:
            print("No role assignments found.")
            return

        for r in records:
            print("  " + r.get_employeeID() + " | " + r.get_employeeName() + " | " + r.get_role() + " | " + r.get_department() + " | Supervisor: " + r._supervisorID)

    # DISPLAY MENU (Overridden)
    def display_menu(self):
        while True:
            print("\n================================")
            print("ROLE & HIERARCHY MANAGEMENT")
            print("================================")
            print("Logged in as: " + self._name)
            print("[1] Assign Role & Hierarchy")
            print("[2] Modify Role / Supervisor")
            print("[3] Delete Role Assignment")
            print("[4] View Role & Hierarchy")
            print("[0] Back")

            choice = input("Enter choice: ")

            if choice == "1":
                emp_id = input("Employee ID (e.g.: EMP-1001): ")
                emp_name = input("Employee Name: ")
                role = input("Role (Cook/Manager/Attendant/Mechanic): ")
                dept = input("Department (Food Service/Maintenance/Administration): ")
                sup = input("Supervisor ID (or None): ")
                self.assignRole(emp_id, emp_name, role, dept, sup)

            elif choice == "2":
                emp_id = input("Employee ID to modify: ")
                new_role = input("New Role (Cook/Manager/Attendant/Mechanic): ")
                new_sup = input("New Supervisor ID (or None): ")
                self.modifyRole(emp_id, new_role, new_sup)

            elif choice == "3":
                emp_id = input("Employee ID to delete: ")
                self.deleteRole(emp_id)

            elif choice == "4":
                emp_id = input("Enter Employee ID or press Enter for all: ")
                self.viewHierarchy(emp_id if emp_id else None)

            elif choice == "0":
                break

            else:
                print("Invalid choice, please try again. Choices must be 0, 1, 2, 3, or 4.")


if __name__ == "__main__":
    hr = RoleHierarchyManager("HR-01", "Ammar Safwan", "ammar@unimas.my")
    hr.display_menu()
