-- SQL script for the employee table (also run automatically by EmployeeDAO)
CREATE TABLE IF NOT EXISTS employee (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT    NOT NULL,
    position  TEXT    NOT NULL,
    salary    REAL    NOT NULL,
    hire_date TEXT    NOT NULL
);

-- examples of the other queries used by EmployeeDAO
-- INSERT INTO employee(name, position, salary, hire_date) VALUES ('Aibek Toktogulov', 'Backend Developer', 85000, '2023-02-15');
-- SELECT id, name, position, salary, hire_date FROM employee;
-- SELECT id, name, position, salary, hire_date FROM employee WHERE id = 1;
-- UPDATE employee SET name = ?, position = ?, salary = ?, hire_date = ? WHERE id = ?;
-- DELETE FROM employee WHERE id = ?;
