class User:
    def __init__(self, userID, name, email, roleType="User"):
        self.__userID = userID
        self.__name = name
        self.__email = email
        self.__roleType = roleType

    # Getters & Setters (Encapsulation)
    def get_userID(self):
        return self.__userID

    def set_userID(self, userID):
        self.__userID = userID

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_email(self):
        return self.__email

    def set_email(self, email):
        self.__email = email

    def get_roleType(self):
        return self.__roleType

    # Polymorphic Methods (Overridden by Subclasses)
    def get_permissions(self):
        return ["VIEW_SELF"]

    def display_menu(self):
        print("USER MENU")


class HRAdministrator(User):
    def __init__(self, userID, name, email, adminLevel="Full"):
        super().__init__(userID, name, email, "HR Administrator")
        self.__adminLevel = adminLevel
        self.__department = "Human Resources"
        self.__clearanceCode = "HR-ALL"

    def get_adminLevel(self):
        return self.__adminLevel

    def set_adminLevel(self, adminLevel):
        self.__adminLevel = adminLevel

    def get_department(self):
        return self.__department

    def get_clearanceCode(self):
        return self.__clearanceCode

    def get_permissions(self):
        return ["ASSIGN_ROLE", "MODIFY_HIERARCHY", "DELETE_ROLE", "VIEW_HIERARCHY"]

    def display_menu(self):
        print("HR ADMINISTRATOR MENU")


class Manager(User):
    def __init__(self, userID, name, email, department="Operations"):
        super().__init__(userID, name, email, "Manager")
        self.__department = department
        self.__accessLevel = "Level 3"
        self.__shiftScope = "All Shifts"

    def get_department(self):
        return self.__department

    def set_department(self, department):
        self.__department = department

    def get_accessLevel(self):
        return self.__accessLevel

    def set_accessLevel(self, accessLevel):
        self.__accessLevel = accessLevel

    def get_shiftScope(self):
        return self.__shiftScope

    def get_permissions(self):
        return ["MANAGE_SHIFT", "LOG_DISCIPLINARY", "VIEW_TEAM"]

    def display_menu(self):
        print("MANAGER MENU")


class Employee(User):
    def __init__(self, userID, name, email, role="Staff"):
        super().__init__(userID, name, email, "Employee")
        self.__role = role
        self.__leaveBalance = 14
        self.__employmentStatus = "Active"

    def get_role(self):
        return self.__role

    def set_role(self, role):
        self.__role = role

    def get_leaveBalance(self):
        return self.__leaveBalance

    def set_leaveBalance(self, leaveBalance):
        self.__leaveBalance = leaveBalance

    def get_employmentStatus(self):
        return self.__employmentStatus

    def get_permissions(self):
        return ["CLOCK_IN_OUT", "REQUEST_LEAVE", "VIEW_SELF"]

    def display_menu(self):
        print("EMPLOYEE MENU")