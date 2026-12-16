from user import Manager

class DisciplinaryRecord:
    def __init__(self, incidentID, employeeID, warningLevel, status="Active"):
        self.__incidentID = incidentID
        self.__employeeID = employeeID
        self.__warningLevel = warningLevel
        self.__status = status

    def get_incidentID(self):
        return self.__incidentID

    def get_employeeID(self):
        return self.__employeeID

    def get_warningLevel(self):
        return self.__warningLevel

    def get_status(self):
        return self.__status

    def set_warningLevel(self, level):
        self.__warningLevel = level

    def set_status(self, status):
        self.__status = status


class DisciplinarySecurityManager(Manager):
    def __init__(self, userID, name, email, department="Security & HR", securityAccessLevel="Level 3"):
        super().__init__(userID, name, email, department)
        self.__incidentLogs = []
        self.__totalWarningsIssued = 0
        self.__securityAccessLevel = securityAccessLevel
        self.__auditCounter = 0

    def logDisciplinaryIncident(self, incidentID, employeeID, warningLevel):
        new_record = DisciplinaryRecord(incidentID, employeeID, warningLevel)
        self.__incidentLogs.append(new_record)
        self.__totalWarningsIssued += 1
        self.__auditCounter += 1
        print(f"\n[SUCCESS] Incident {incidentID} logged for Employee {employeeID}.")
        return True

    def modifyWarningRecord(self, incidentID, new_status):
        for record in self.__incidentLogs:
            if record.get_incidentID() == incidentID:
                record.set_status(new_status)
                self.__auditCounter += 1
                print(f"\n[SUCCESS] Status for Incident {incidentID} updated to '{new_status}'.")
                return True
        print(f"\n[ERROR] Incident ID {incidentID} not found.")
        return False

    def removeIncidentLog(self, incidentID):
        for record in self.__incidentLogs:
            if record.get_incidentID() == incidentID:
                self.__incidentLogs.remove(record)
                self.__auditCounter += 1
                print(f"\n[SUCCESS] Incident {incidentID} removed from logs.")
                return True
        print(f"\n[ERROR] Incident ID {incidentID} not found.")
        return False

    def verifySecurityAccess(self, requiredLevel="Level 3"):
        if self.__securityAccessLevel == requiredLevel:
            print(f"\n[ACCESS GRANTED] User {self.get_userID()} verified for {requiredLevel}.")
            return True
        else:
            print(f"\n[ACCESS DENIED] Insufficient security privileges.")
            return False

    def viewIncidentLogs(self):
        print("\n+-------------------------------------------------------------------------+")
        print("|                        DISCIPLINARY INCIDENT LOGS                       |")
        print("+---------------+---------------+------------------+----------------------+")
        if not self.__incidentLogs:
            print("|                     No records found in the system.                     |")
        else:
            print(f"| {'INCIDENT ID':<13} | {'EMPLOYEE ID':<13} | {'WARNING LEVEL':<16} | {'STATUS':<20} |")
            print("+---------------+---------------+------------------+----------------------+")
            for rec in self.__incidentLogs:
                print(f"| {rec.get_incidentID():<13} | {rec.get_employeeID():<13} | {rec.get_warningLevel():<16} | {rec.get_status():<20} |")
        print("+---------------+---------------+------------------+----------------------+\n")

    def display_menu(self):
        while True:
            print("\n=====================================================")
            print("     DISCIPLINARY & SECURITY MANAGEMENT SYSTEM       ")
            print("=====================================================")
            print(f"Logged in as: {self.get_name()} ({self.get_department()})")
            print("[1] Log New Disciplinary Incident (Add)")
            print("[2] Modify Warning Record Status (Modify)")
            print("[3] Remove Incident Log (Delete)")
            print("[4] Verify Employee Security Access (Check)")
            print("[5] View All Disciplinary Incident Logs (View)")
            print("[0] Back to Main Menu")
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
                print("Returning to Main Menu...")
                break
            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    app = DisciplinarySecurityManager("MGR01", "Syafirah", "syafirah@unimas.my")
    app.display_menu()