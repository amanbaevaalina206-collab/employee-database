import sqlite3

from employee import Employee


class EmployeeDAO:
    """Data Access Object: all SQL for the employee table is here.
    The rest of the program works only with Employee objects."""

    def __init__(self, database_name="employee_db.sqlite"):
        self.__conn = sqlite3.connect(database_name)
        self.__cursor = self.__conn.cursor()
        self.create_table()

    def create_table(self):
        sql = '''
            CREATE TABLE IF NOT EXISTS employee (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                name      TEXT NOT NULL,
                position  TEXT NOT NULL,
                salary    REAL NOT NULL,
                hire_date TEXT NOT NULL
            )
        '''
        self.__cursor.execute(sql)
        self.__conn.commit()

    @staticmethod
    def __row_to_employee(row):
        return Employee(id=row[0], name=row[1], position=row[2],
                        salary=row[3], hire_date=row[4])

    def insert(self, employee: Employee):
        """INSERT a new employee. Sets the new id on the object and returns it."""
        sql = '''
            INSERT INTO employee(name, position, salary, hire_date)
            VALUES (?, ?, ?, ?)
        '''
        self.__cursor.execute(sql, (employee.get_name(), employee.get_position(),
                                    employee.get_salary(), employee.get_hire_date()))
        self.__conn.commit()
        employee.set_id(self.__cursor.lastrowid)
        return employee.get_id()

    def get_by_id(self, id: int):
        """SELECT one employee by id. Returns an Employee, or None if not found."""
        sql = '''
            SELECT id, name, position, salary, hire_date
            FROM employee
            WHERE id = ?
        '''
        self.__cursor.execute(sql, (id,))
        row = self.__cursor.fetchone()
        return self.__row_to_employee(row) if row else None

    def get_all(self):
        """SELECT all employees. Returns a list of Employee objects."""
        sql = '''
            SELECT id, name, position, salary, hire_date
            FROM employee
            ORDER BY id
        '''
        self.__cursor.execute(sql)
        return [self.__row_to_employee(row) for row in self.__cursor.fetchall()]

    def update(self, employee: Employee):
        """UPDATE the row with employee's id. Returns the number of changed rows (0 or 1)."""
        sql = '''
            UPDATE employee
            SET name = ?, position = ?, salary = ?, hire_date = ?
            WHERE id = ?
        '''
        self.__cursor.execute(sql, (employee.get_name(), employee.get_position(),
                                    employee.get_salary(), employee.get_hire_date(),
                                    employee.get_id()))
        self.__conn.commit()
        return self.__cursor.rowcount

    def delete(self, id: int):
        """DELETE the employee with this id. Returns the number of deleted rows (0 or 1)."""
        sql = '''
            DELETE FROM employee
            WHERE id = ?
        '''
        self.__cursor.execute(sql, (id,))
        self.__conn.commit()
        return self.__cursor.rowcount

    def close(self):
        self.__conn.close()
