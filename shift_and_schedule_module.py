from user import Manager

class ShiftRecord:
    def __init__(self, shiftID, employeeID, employeeRole, shiftType, date):
        self.__shiftID = shiftID
        self.__employeeID = employeeID
        self.__employeeRole = employeeRole
        self.__shiftType = shiftType
        self.__date = date

    # Getters
    def get_shiftID(self):
        return self.__shiftID

    def get_employeeID(self):
        return self.__employeeID

    def get_employeeRole(self):
        return self.__employeeRole

    def get_shiftType(self):
        return self.__shiftType

    def get_date(self):
        return self.__date

    # Setters
    def set_shiftType(self, shiftType):
        self.__shiftType = shiftType

    def set_date(self, date):
        self.__date = date


class ShiftScheduleManager(Manager):
    def __init__(self, userID, name, email, department="Operations"):
        super().__init__(userID, name, email, department)
        self.__roster = []
        self.__counter = 1001

    # ADD SHIFT
    def assignShift(self, employeeID, employeeRole, shiftType, date):

        if shiftType not in ("Morning", "Afternoon"):
            print("Error: Shift must be Morning or Afternoon.")
            return

        # SINGLE SHIFT RULE
        for s in self.__roster:
            if s.get_employeeID() == employeeID and s.get_date() == date:
                print("Error: " + employeeID + " already has a " + s.get_shiftType() + " shift on " + date + ".")
                return

        shiftID = "SFT-" + str(self.__counter)
        self.__counter += 1

        self.__roster.append(
            ShiftRecord(shiftID, employeeID, employeeRole, shiftType, date)
        )

        print("Assigned " + shiftID + ": " + employeeID + " (" + employeeRole + ") -> " + shiftType + " on " + date + " successfully.")

    # MODIFY SHIFT
    def modifyShift(self, shiftID, newShiftType, newDate):

        if newShiftType not in ("Morning", "Afternoon"):
            print("Error: Shift must be Morning or Afternoon.")
            return

        for s in self.__roster:
            if s.get_shiftID() == shiftID:

                for other in self.__roster:
                    if (other.get_shiftID() != shiftID
                        and other.get_employeeID() == s.get_employeeID()
                        and other.get_date() == newDate):

                        print("Error: " + s.get_employeeID() + " already has a " + other.get_shiftType() + " shift on " + newDate + ".")
                        return

                s.set_shiftType(newShiftType)
                s.set_date(newDate)

                print("Updated " + shiftID + " to " + newShiftType + " on " + newDate + " successfully.")
                return

        print("Error: Shift ID " + shiftID + " not found.")

    # DELETE SHIFT
    def deleteShift(self, shiftID):

        for s in self.__roster:
            if s.get_shiftID() == shiftID:
                self.__roster.remove(s)
                print("Deleted " + shiftID + " successfully.")
                return

        print("Error: Shift ID " + shiftID + " not found.")

    # ROLE COVERAGE ALERT
    def check_roleCoverage(self, date, shiftType):

        required_roles = ["Cook", "Manager", "Attendant", "Mechanic"]

        for role in required_roles:
            matches = [
                s for s in self.__roster
                if s.get_date() == date
                and s.get_shiftType() == shiftType
                and s.get_employeeRole() == role
            ]

            if len(matches) == 0:
                print("[Warning] No " + role + " scheduled for " + shiftType + " shift on " + date + "!")

    # VIEW ROSTER
    def view_roster(self, date=None):

        print("\n--- DAILY OPERATIONAL ROSTER ---")

        records = [
            s for s in self.__roster
            if date is None or s.get_date() == date
        ]

        if not records:
            print("No shifts scheduled.")
            return

        for period in ("Morning", "Afternoon"):

            print("\n[" + period + " Shift]")

            matches = [
                s for s in records
                if s.get_shiftType() == period
            ]

            if not matches:
                print("  (None)")

            for s in matches:
                print("  " + s.get_shiftID() + " | " + s.get_date() + " | " + s.get_employeeID() + " (" + s.get_employeeRole() + ")")

            if date:
                self.check_roleCoverage(date, period)

    # DISPLAY MENU
    def display_menu(self):

        while True:
            print("\n================================")
            print("SHIFT & SCHEDULE MANAGEMENT")
            print("================================")
            print("[1] Assign Shift")
            print("[2] Modify Shift")
            print("[3] Delete Shift")
            print("[4] View Roster")
            print("[0] Back")

            choice = input("Enter choice: ")

            if choice == "1":
                employeeID = input("Employee ID (e.g.: EMP-1001): ")
                role = input("Role (Cook/Manager/Attendant/Mechanic): ")
                shift = input("Shift (Morning/Afternoon): ")
                date = input("Date (YYYY-MM-DD): ")
                self.assignShift(employeeID, role, shift, date)

            elif choice == "2":
                sid = input("Shift ID (e.g.: SFT-1001): ")
                newShiftType = input("New Shift (Morning/Afternoon): ")
                newDate = input("New Date (YYYY-MM-DD): ")
                self.modifyShift(sid, newShiftType, newDate)

            elif choice == "3":
                sid = input("Shift ID to delete: ")
                self.deleteShift(sid)

            elif choice == "4":
                d = input("Enter Date (YYYY-MM-DD) or press Enter for all: ")
                self.view_roster(d if d else None)

            elif choice == "0":
                break

            else:
                print("Invalid choice, please try again. Choices must be 0, 1, 2, 3, or 4.")


if __name__ == "__main__":
    mgr = ShiftScheduleManager("MGR-01", "Manager Name", "mgr@ems.com")
    mgr.display_menu()