# Assignment 7: Employee Database

A Python application that manages employee data in an **SQLite** database. It has an entity class `Employee` and a DAO class `EmployeeDAO` with full CRUD operations (Create, Read, Update, Delete).

## Project structure
```
employee-database/
├── employee.py             # Employee entity class
├── employee_dao.py         # EmployeeDAO: all SQL / CRUD operations
├── main.py                 # main(): demonstrates every CRUD operation
├── create_table.sql        # SQL script of the table
├── employee_db.sqlite      # the SQLite database (can be opened in DBeaver)
├── tests/
│   └── test_employee_dao.py
├── sample_output.txt       # sample output of main.py
├── screenshots/            # table.png, output.png, tests.png
└── README.md
```

## How to run
Python 3.8 or newer is required. `sqlite3` is part of the standard library, so nothing needs to be installed.

```bash
python main.py              # creates employee_db.sqlite (if needed) and runs the CRUD demo
python -m unittest -v       # runs the tests (they use an in-memory database)
```
To look at the table, open `employee_db.sqlite` in **DBeaver**: New Connection, then SQLite, then choose the file.

## Database
Database: `employee_db` (file `employee_db.sqlite`). Table: `employee`.

| Column | Type | Notes |
|--------|------|-------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `name` | TEXT | NOT NULL |
| `position` | TEXT | NOT NULL |
| `salary` | REAL | NOT NULL |
| `hire_date` | TEXT | NOT NULL, format `YYYY-MM-DD` |

```sql
CREATE TABLE IF NOT EXISTS employee (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL,
    position  TEXT NOT NULL,
    salary    REAL NOT NULL,
    hire_date TEXT NOT NULL
);
```
The table is created automatically by `EmployeeDAO`. The same SQL is in `create_table.sql`.

## Classes

### `Employee` (`employee.py`): entity class
One object is one row of the `employee` table. All fields are private, so they are read and changed through getters and setters.

| Member | Description |
|--------|-------------|
| `__init__(id=None, name=None, position=None, salary=None, hire_date=None)` | Constructor. `Employee()` creates an empty object, and `Employee(name=..., ...)` creates a new employee. `id` stays `None` until the employee is inserted into the database |
| `get_id()`, `get_name()`, `get_position()`, `get_salary()`, `get_hire_date()` | Getters |
| `set_id()`, `set_name()`, `set_position()`, `set_salary()`, `set_hire_date()` | Setters. `set_salary` rejects negative values |
| `__str__()` | `Id: 1, Name: ..., Position: ..., Salary: 85,000.00, Hire date: 2023-02-15` |
| `__repr__()`, `__eq__()` | Developer representation and comparison (used in tests) |

> The instruction lists `hire_date` as *real* for the class but *text* for the table. The program uses **text** (`'YYYY-MM-DD'`) in both, so the class matches the table.

### `EmployeeDAO` (`employee_dao.py`): Data Access Object
All SQL code lives only in this class. The rest of the program works with `Employee` objects. Queries use `?` parameters, which protects against SQL injection.

| Method | SQL | Returns |
|--------|-----|---------|
| `__init__(database_name="employee_db.sqlite")` | connects and calls `create_table()` | — |
| `create_table()` | `CREATE TABLE IF NOT EXISTS` | — |
| `insert(employee)` | `INSERT INTO employee ...` | the new `id` (also set on the object) |
| `get_by_id(id)` | `SELECT ... WHERE id = ?` | `Employee`, or `None` |
| `get_all()` | `SELECT ... ORDER BY id` | list of `Employee` |
| `update(employee)` | `UPDATE employee SET ... WHERE id = ?` | number of updated rows (1 or 0) |
| `delete(id)` | `DELETE FROM employee WHERE id = ?` | number of deleted rows (1 or 0) |
| `close()` | closes the connection | — |

### Usage example
```python
from employee import Employee
from employee_dao import EmployeeDAO

dao = EmployeeDAO("employee_db.sqlite")
new_id = dao.insert(Employee(name="Aibek", position="Developer", salary=80000, hire_date="2023-01-10"))
e = dao.get_by_id(new_id)
e.set_salary(90000)
dao.update(e)
dao.delete(new_id)
for employee in dao.get_all():
    print(employee)
dao.close()
```

## `main()`: CRUD test
1. Fills the table with 4 employees the first time it runs.
2. **insert** a new employee.
3. **get_by_id** shows that employee.
4. **get_all** shows everyone.
5. **update** changes the position and salary, and the result is shown.
6. **delete** removes the employee, and `get_by_id` then returns `None`.

## Screenshots

### Employee table (`employee_db.sqlite`)
![Employee table](screenshots/table.png)

### Program output (`python main.py`)
![Program output](screenshots/output.png)

### Test output
![Test output](screenshots/tests.png)

## Unit tests (`tests/test_employee_dao.py`)
15 tests. The DAO tests use `EmployeeDAO(":memory:")`, a temporary in-memory database, so the real file is not changed.

- **TestEmployee (6):**
  - getters and setters;
  - a negative salary raises an error;
  - the default constructor;
  - private fields cannot be accessed directly;
  - `__str__`.
- **TestEmployeeDAO (9):**
  - the table starts empty;
  - `insert` returns auto-increment ids 1, 2;
  - `get_by_id`, and `get_by_id` with a missing id returns `None`;
  - `get_all`;
  - `update`, and `update` of a missing id returns 0;
  - `delete`, and `delete` of a missing id returns 0.

## Sample input/output
Input: `python main.py`. The program needs no keyboard input, and `main()` runs every CRUD operation itself.
```

--- All employees (get_all) ---
Id: 1, Name: Aibek Toktogulov, Position: Backend Developer, Salary: 85,000.00, Hire date: 2023-02-15
Id: 2, Name: Nurzhan Abdyraeva, Position: Project Manager, Salary: 95,000.00, Hire date: 2021-09-01
Id: 3, Name: Bakyt Sultanov, Position: QA Engineer, Salary: 60,000.00, Hire date: 2024-04-10
Id: 4, Name: Cholpon Mamatova, Position: UI/UX Designer, Salary: 70,000.00, Hire date: 2022-11-20

1. insert(): new employee added with id = 5

2. get_by_id(5):
Id: 5, Name: Alina Amanbaeva, Position: Junior Python Developer, Salary: 50,000.00, Hire date: 2026-12-21

--- 3. get_all() after insert ---
Id: 1, Name: Aibek Toktogulov, Position: Backend Developer, Salary: 85,000.00, Hire date: 2023-02-15
Id: 2, Name: Nurzhan Abdyraeva, Position: Project Manager, Salary: 95,000.00, Hire date: 2021-09-01
Id: 3, Name: Bakyt Sultanov, Position: QA Engineer, Salary: 60,000.00, Hire date: 2024-04-10
Id: 4, Name: Cholpon Mamatova, Position: UI/UX Designer, Salary: 70,000.00, Hire date: 2022-11-20
Id: 5, Name: Alina Amanbaeva, Position: Junior Python Developer, Salary: 50,000.00, Hire date: 2026-12-21

4. update(): 1 row updated
Id: 5, Name: Alina Amanbaeva, Position: Python Developer, Salary: 65,000.00, Hire date: 2026-12-21

5. delete(5): 1 row deleted
get_by_id(5) after delete: None

--- get_all() after delete ---
Id: 1, Name: Aibek Toktogulov, Position: Backend Developer, Salary: 85,000.00, Hire date: 2023-02-15
Id: 2, Name: Nurzhan Abdyraeva, Position: Project Manager, Salary: 95,000.00, Hire date: 2021-09-01
Id: 3, Name: Bakyt Sultanov, Position: QA Engineer, Salary: 60,000.00, Hire date: 2024-04-10
Id: 4, Name: Cholpon Mamatova, Position: UI/UX Designer, Salary: 70,000.00, Hire date: 2022-11-20
```
