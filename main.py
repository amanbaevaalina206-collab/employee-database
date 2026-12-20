from employee import Employee
from employee_dao import EmployeeDAO

SAMPLE_EMPLOYEES = [
    Employee(name="Aibek Toktogulov", position="Backend Developer", salary=85000, hire_date="2023-02-15"),
    Employee(name="Nurzhan Abdyraeva", position="Project Manager", salary=95000, hire_date="2021-09-01"),
    Employee(name="Bakyt Sultanov", position="QA Engineer", salary=60000, hire_date="2024-04-10"),
    Employee(name="Cholpon Mamatova", position="UI/UX Designer", salary=70000, hire_date="2022-11-20"),
]


def print_all(dao, title):
    print(f"\n--- {title} ---")
    for e in dao.get_all():
        print(e)


def main():
    dao = EmployeeDAO("employee_db.sqlite")

    # fill the table the first time the program runs
    if not dao.get_all():
        for e in SAMPLE_EMPLOYEES:
            dao.insert(e)
    print_all(dao, "All employees (get_all)")

    # 1. CREATE: insert a new employee
    new_employee = Employee(name="Alina Amanbaeva", position="Junior Python Developer",
                            salary=50000, hire_date="2026-12-21")
    new_id = dao.insert(new_employee)
    print(f"\n1. insert(): new employee added with id = {new_id}")

    # 2. READ: get by id
    found = dao.get_by_id(new_id)
    print(f"\n2. get_by_id({new_id}):\n{found}")

    # 3. READ: get all
    print_all(dao, "3. get_all() after insert")

    # 4. UPDATE: promotion and raise
    found.set_position("Python Developer")
    found.set_salary(65000)
    changed = dao.update(found)
    print(f"\n4. update(): {changed} row updated")
    print(dao.get_by_id(new_id))

    # 5. DELETE
    deleted = dao.delete(new_id)
    print(f"\n5. delete({new_id}): {deleted} row deleted")
    print(f"get_by_id({new_id}) after delete: {dao.get_by_id(new_id)}")
    print_all(dao, "get_all() after delete")

    dao.close()


if __name__ == "__main__":
    main()
