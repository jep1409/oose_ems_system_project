class User:
    def __init__(self, userID, name, email):
        self.__userID = userID
        self.__name = name
        self.__email = email

    # Getters
    def get_userID(self):
        return self.__userID

    def get_name(self):
        return self.__name

    def get_email(self):
        return self.__email

    def display_menu(self):
        print("USER MENU")


class Manager(User):
    def __init__(self, userID, name, email, department="Operations"):
        super().__init__(userID, name, email)
        self.__department = department

    # Getter
    def get_department(self):
        return self.__department

    def display_menu(self):
        print("MANAGER MENU")

class DisciplinaryRecord:
    def __init__(self, incidentID, employeeID, warningLevel, status="Active"):
        self._incidentID = incidentID
        self._employeeID = employeeID
        self._warningLevel = warningLevel
        self._status = status

    def get_incidentID(self):
        return self._incidentID

    def get_employeeID(self):
        return self._employeeID

    def get_warningLevel(self):
        return self._warningLevel

    def set_warningLevel(self, level):
        self._warningLevel = level

    def set_status(self, status):
        self._status = status


class DisciplinarySecurityManager(Manager):
    def __init__(self, userID, name, email, department="Security & HR", securityAccessLevel="Level 3"):
        super().__init__(userID, name, email, department)
        self._incidentLogs = []
        self._totalWarningsIssued = 0
        self._securityAccessLevel = securityAccessLevel
        self._auditCounter = 0

    # 1. ADD Functionality
    def logDisciplinaryIncident(self, incidentID, employeeID, warningLevel):
        new_record = DisciplinaryRecord(incidentID, employeeID, warningLevel)
        self._incidentLogs.append(new_record)
        self._totalWarningsIssued += 1
        self._auditCounter += 1
        print(f"\n[SUCCESS] Incident {incidentID} logged for Employee {employeeID}.")
        return True

    # 2. MODIFY Functionality
    def modifyWarningRecord(self, incidentID, new_status):
        for record in self._incidentLogs:
            if record.get_incidentID() == incidentID:
                record.set_status(new_status)
                self._auditCounter += 1
                print(f"\n[SUCCESS] Status for Incident {incidentID} updated to '{new_status}'.")
                return True
        print(f"\n[ERROR] Incident ID {incidentID} not found.")
        return False

    # 3. DELETE Functionality
    def removeIncidentLog(self, incidentID):
        for record in self._incidentLogs:
            if record.get_incidentID() == incidentID:
                self._incidentLogs.remove(record)
                self._auditCounter += 1
                print(f"\n[SUCCESS] Incident {incidentID} removed from logs.")
                return True
        print(f"\n[ERROR] Incident ID {incidentID} not found.")
        return False

    # 4. VERIFY / CHECK Functionality
    def verifySecurityAccess(self, requiredLevel="Level 3"):
        if self._securityAccessLevel == requiredLevel:
            print(f"\n[ACCESS GRANTED] User {self._userID} verified for {requiredLevel}.")
            return True
        else:
            print(f"\n[ACCESS DENIED] Insufficient security privileges.")
            return False

    # 5. VIEW Functionality
    def viewIncidentLogs(self):
        print("\n+-------------------------------------------------------------------------+")
        print("|                        DISCIPLINARY INCIDENT LOGS                       |")
        print("+---------------+---------------+------------------+----------------------+")
        if not self._incidentLogs:
            print("|                     No records found in the system.                     |")
        else:
            print(f"| {'INCIDENT ID':<13} | {'EMPLOYEE ID':<13} | {'WARNING LEVEL':<16} | {'STATUS':<20} |")
            print("+---------------+---------------+------------------+----------------------+")
            for rec in self._incidentLogs:
                print(f"| {rec.get_incidentID():<13} | {rec.get_employeeID():<13} | {rec.get_warningLevel():<16} | {rec._status:<20} |")
        print("+---------------+---------------+------------------+----------------------+\n")

    # OVERRIDE display_menu (Polymorphism)
    def display_menu(self):
        while True:
            print("\n=====================================================")
            print("     DISCIPLINARY & SECURITY MANAGEMENT SYSTEM       ")
            print("=====================================================")
            print(f"Logged in as: {self._name} ({self._department})")
            print("[1] Log New Disciplinary Incident (Add)")
            print("[2] Modify Warning Record Status (Modify)")
            print("[3] Remove Incident Log (Delete)")
            print("[4] Verify Employee Security Access (Check)")
            print("[5] View All Disciplinary Incident Logs (View)")
            print("[0] Back to Main Manager Menu")
            print("=====================================================")
            
            choice = input("Enter your choice (0-5): ")
            
            if choice == '1':
                inc_id = input("Enter Incident ID (e.g. INC01): ")
                emp_id = input("Enter Employee ID (e.g. EMP101): ")
                warn_lvl = input("Enter Warning Level (Written/Verbal/Final): ")
                self.logDisciplinaryIncident(inc_id, emp_id, warn_lvl)
            elif choice == '2':
                inc_id = input("Enter Incident ID to modify: ")
                status = input("Enter new status (Active/Resolved/Under Review): ")
                self.modifyWarningRecord(inc_id, status)
            elif choice == '3':
                inc_id = input("Enter Incident ID to delete: ")
                self.removeIncidentLog(inc_id)
            elif choice == '4':
                req_lvl = input("Enter Required Security Level (e.g. Level 3): ")
                self.verifySecurityAccess(req_lvl)
            elif choice == '5':
                self.viewIncidentLogs()
            elif choice == '0':
                print("Exiting Disciplinary & Security Module...")
                break
            else:
                print("Invalid choice! Please try again.")

# ==========================================
# DRIVER CODE ( FOR TEST RUN)
# ==========================================
if __name__ == "__main__":
    app = DisciplinarySecurityManager("MGR01", "Syafirah", "syafirah@unimas.my")
    app.display_menu()