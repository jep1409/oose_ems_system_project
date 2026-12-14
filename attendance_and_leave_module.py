class User:
    def __init__(self, userID: str, name: str, email: str, roleType: str = "Employee"):
        self.__userID = userID
        self.__name = name
        self.__email = email
        self.__roleType = roleType

    def get_userID(self) -> str:
        return self.__userID

    def get_name(self) -> str:
        return self.__name

    def get_email(self) -> str:
        return self.__email

    def display_menu(self):
        print(f"User Menu ({self.__name} - {self.__roleType})")


class Employee(User):
    def __init__(
        self,
        userID: str,
        name: str,
        email: str,
        role: str = "Staff",
        leaveBalance: int = 12,
        employmentStatus: str = "Active",
        overtimeHours: float = 0.0,
    ):
        super().__init__(userID, name, email, roleType="Employee")
        self.__role = role
        self.__leaveBalance = leaveBalance
        self.__employmentStatus = employmentStatus
        self.__overtimeHours = float(overtimeHours)

    def get_role(self) -> str:
        return self.__role

    def get_leaveBalance(self) -> int:
        return self.__leaveBalance

    def set_leaveBalance(self, new_balance: int):
        self.__leaveBalance = max(0, int(new_balance))

    def add_overtimeHours(self, hours: float):
        self.__overtimeHours = round(self.__overtimeHours + max(0.0, float(hours)), 2)

    def get_overtimeHours(self) -> float:
        return self.__overtimeHours

    def get_permissions(self) -> list:
        return ["ATTENDANCE_CLOCK", "LEAVE_REQUEST", "VIEW_SUMMARY"]

    def display_menu(self):
        print(f"Employee Menu ({self.get_name()} - {self.__role})")


class AttendanceLeaveRecord:
    def __init__(
        self,
        recordID: str,
        employeeID: str,
        date: str,
        clockInTime: str = "",
        clockOutTime: str = "",
        leaveType: str = "None",
        status: str = "Recorded",
        overtimeHours: float = 0.0,
    ):
        self.__recordID = recordID
        self.__employeeID = employeeID
        self.__date = date
        self.__clockInTime = clockInTime
        self.__clockOutTime = clockOutTime
        self.__leaveType = leaveType
        self.__status = status
        self.__overtimeHours = float(overtimeHours)

    def calculateOvertime(self, hours_worked: float = 8.0, standard_hours: float = 8.0) -> float:
        ot = round(max(0.0, float(hours_worked) - float(standard_hours)), 2)
        self.__overtimeHours = ot
        return ot

    def updateStatus(self, new_status: str = "Updated") -> bool:
        if not new_status or not new_status.strip():
            return False
        self.__status = new_status.strip()
        return True

    def getRecordSummary(self) -> str:
        return (
            f"[{self.__recordID}] Date: {self.__date} | In: {self.__clockInTime or '-'} | "
            f"Out: {self.__clockOutTime or '-'} | Leave: {self.__leaveType} | "
            f"OT: {self.__overtimeHours}h | Status: {self.__status}"
        )

    def displayRecord(self):
        print(self.getRecordSummary())


class AttendanceLeaveEmployee(Employee):
    def __init__(
        self,
        userID: str,
        name: str,
        email: str,
        role: str = "Staff",
        shiftType: str = "Morning",
        shiftStartTime: str = "08:00",
        shiftEndTime: str = "17:00",
        leaveBalance: int = 12,
        employmentStatus: str = "Active",
    ):
        super().__init__(
            userID=userID,
            name=name,
            email=email,
            role=role,
            leaveBalance=leaveBalance,
            employmentStatus=employmentStatus,
            overtimeHours=0.0,
        )
        self.__shiftType = shiftType
        self.__shiftStartTime = shiftStartTime
        self.__shiftEndTime = shiftEndTime
        self.__activeClockIn = False
        self.__records = []
        self.__recordCounter = 1

    def __nextRecordID(self) -> str:
        rec_id = f"REC-{self.__recordCounter:03d}"
        self.__recordCounter += 1
        return rec_id

    def __is_valid_time(self, value: str) -> bool:
        if not isinstance(value, str):
            return False
        clean = value.strip()
        parts = clean.split(":")
        if len(parts) != 2:
            return False
        hh, mm = parts
        if len(hh) != 2 or len(mm) != 2:
            return False
        if not (hh.isdigit() and mm.isdigit()):
            return False
        hour = int(hh)
        minute = int(mm)
        return 0 <= hour <= 23 and 0 <= minute <= 59

    # Polymorphism: overrides display_menu()
    def display_menu(self):
        print("[Method Called] AttendanceLeaveEmployee.display_menu()")
        while True:
            print("\n--- Attendance & Leave ---")
            print("1. Clock In")
            print("2. Clock Out")
            print("3. Submit Leave Request")
            print("4. View Attendance Summary")
            print("0. Exit")
            choice = input("Choice: ").strip()

            if choice == "1":
                custom_time = input(f"Clock-in time HH:MM (Enter for {self.__shiftStartTime}): ").strip()
                if custom_time:
                    self.clockIn(custom_time)
                else:
                    self.clockIn()
            elif choice == "2":
                custom_out = input(f"Clock-out time HH:MM (Enter for {self.__shiftEndTime}): ").strip()
                raw_hrs = input("Hours worked (Enter for 8.0): ").strip()
                if raw_hrs:
                    try:
                        hrs = float(raw_hrs)
                    except ValueError:
                        print("Invalid hours input. Please enter a number.")
                        continue
                else:
                    hrs = 8.0
                out_time = custom_out if custom_out else None
                self.clockOut(out_time, hrs)
            elif choice == "3":
                self.submitLeaveRequest()
            elif choice == "4":
                self.viewAttendanceSummary()
            elif choice == "0":
                break
            else:
                print("Invalid choice.")

    # Polymorphism (overloading via optional arguments)
    def clockIn(self, clock_in_time: str = None, date: str = "2026-12-09") -> bool:
        time_val = self.__shiftStartTime if clock_in_time is None else str(clock_in_time).strip()
        print(f"[Method Called] AttendanceLeaveEmployee.clockIn('{time_val}', '{date}')")

        if not self.__is_valid_time(time_val):
            print("Invalid time format. Please use HH:MM (e.g. 08:00 or 09:15).")
            return False

        if self.__activeClockIn:
            print("Already clocked in.")
            return False

        status = "Late" if time_val > self.__shiftStartTime else "On Time"
        rec = AttendanceLeaveRecord(
            recordID=self.__nextRecordID(),
            employeeID=self.get_userID(),
            date=date,
            clockInTime=time_val,
            leaveType="None",
            status=status,
            overtimeHours=0.0,
        )
        self.__records.append(rec)
        self.__activeClockIn = True
        print(f"Clocked in at {time_val} [{status}].")
        return True

    # Polymorphism (overloading via optional arguments)
    def clockOut(self, clock_out_time: str = None, hours_worked: float = 8.0, date: str = "2026-12-09") -> bool:
        out_val = self.__shiftEndTime if clock_out_time is None else str(clock_out_time).strip()
        print(f"[Method Called] AttendanceLeaveEmployee.clockOut('{out_val}', {hours_worked}, '{date}')")

        if not self.__is_valid_time(out_val):
            print("Invalid time format. Please use HH:MM (e.g. 17:00 or 18:30).")
            return False

        if not self.__activeClockIn:
            print("Not clocked in yet.")
            return False

        rec = AttendanceLeaveRecord(
            recordID=self.__nextRecordID(),
            employeeID=self.get_userID(),
            date=date,
            clockOutTime=out_val,
            leaveType="None",
            status="Clocked Out",
            overtimeHours=0.0,
        )
        ot = rec.calculateOvertime(hours_worked)
        self.add_overtimeHours(ot)
        self.__records.append(rec)
        self.__activeClockIn = False
        print(f"Clocked out at {out_val}. Overtime added: {ot}h.")
        return True

    # Polymorphism (overloading via optional arguments)
    def submitLeaveRequest(self, leave_type: str = None, days: int = None, date: str = "2026-12-09") -> bool:
        print(f"[Method Called] AttendanceLeaveEmployee.submitLeaveRequest({leave_type}, {days}, '{date}')")
        valid_types = ("Sick", "Annual", "Unpaid")

        if leave_type is None:
            raw_type = input("Leave type (Sick/Annual/Unpaid): ").strip()
            if not raw_type or not raw_type.isalpha():
                print("Invalid leave type. Please enter letters only (Sick, Annual, or Unpaid).")
                return False
            leave_type = raw_type.title()
        else:
            if not isinstance(leave_type, str) or not leave_type.strip().isalpha():
                print("Invalid leave type. Please enter Sick, Annual, or Unpaid.")
                return False
            leave_type = leave_type.strip().title()

        if leave_type not in valid_types:
            print("Invalid leave type. Please enter Sick, Annual, or Unpaid.")
            return False

        if days is None:
            raw_days = input("Days: ").strip() or "1"
            try:
                days = int(raw_days)
            except ValueError:
                print("Invalid days input. Please enter a whole number.")
                return False
        else:
            if isinstance(days, bool) or not isinstance(days, int):
                print("Invalid days input. Please enter a whole number.")
                return False

        if days <= 0:
            print("Invalid days input. Days must be at least 1.")
            return False

        if leave_type in ("Sick", "Annual"):
            current_bal = self.get_leaveBalance()
            if days > current_bal:
                print(f"Not enough leave balance ({current_bal} day(s) remaining).")
                return False
            self.set_leaveBalance(current_bal - days)

        rec = AttendanceLeaveRecord(
            recordID=self.__nextRecordID(),
            employeeID=self.get_userID(),
            date=date,
            leaveType=leave_type,
            status="Approved",
            overtimeHours=0.0,
        )
        self.__records.append(rec)
        print(f"{leave_type} leave for {days} day(s) submitted.")
        return True

    def viewAttendanceSummary(self):
        print("[Method Called] AttendanceLeaveEmployee.viewAttendanceSummary()")
        print(
            f"Employee: {self.get_name()} ({self.get_userID()}) | Shift: {self.__shiftType} "
            f"({self.__shiftStartTime}-{self.__shiftEndTime}) | Total OT: {self.get_overtimeHours()}h | "
            f"Leave Balance: {self.get_leaveBalance()} day(s)"
        )
        if not self.__records:
            print("No attendance or leave records yet.")
            return
        for rec in self.__records:
            rec.displayRecord()


if __name__ == "__main__":
    # Using my own details here just to test the module functionality locally
    emp = AttendanceLeaveEmployee(
        userID="EMP-001",
        name="Mia",
        email="mia@unimas.my",
        role="Staff",
        shiftType="Morning",
        shiftStartTime="08:00",
        shiftEndTime="17:00",
        leaveBalance=12,
    )
    emp.display_menu()
