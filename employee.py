class Employee:
    """Entity class: one row of the employee table."""

    def __init__(self, id=None, name=None, position=None, salary=None, hire_date=None):
        # id is None for a new employee; SQLite gives it a value on insert
        self.__id = id
        self.__name = name
        self.__position = position
        self.__salary = float(salary) if salary is not None else None
        self.__hire_date = hire_date      # text in the format 'YYYY-MM-DD'

    # ---------- getters ----------
    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    def get_hire_date(self):
        return self.__hire_date

    # ---------- setters ----------
    def set_id(self, id):
        self.__id = id

    def set_name(self, name):
        self.__name = name

    def set_position(self, position):
        self.__position = position

    def set_salary(self, salary):
        if salary is not None and salary < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = float(salary) if salary is not None else None

    def set_hire_date(self, hire_date):
        self.__hire_date = hire_date

    # ---------- magic methods ----------
    def __str__(self):
        salary = f"{self.__salary:,.2f}" if self.__salary is not None else "None"
        return (f"Id: {self.__id}, Name: {self.__name}, Position: {self.__position}, "
                f"Salary: {salary}, Hire date: {self.__hire_date}")

    def __repr__(self):
        return (f"Employee(id={self.__id!r}, name={self.__name!r}, "
                f"position={self.__position!r}, salary={self.__salary!r}, "
                f"hire_date={self.__hire_date!r})")

    def __eq__(self, other):
        return isinstance(other, Employee) and repr(self) == repr(other)
