import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from employee import Employee
from employee_dao import EmployeeDAO


class TestEmployee(unittest.TestCase):
    def setUp(self):
        self.e = Employee(1, "Aibek", "Developer", 80000, "2023-01-10")

    def test_getters(self):
        self.assertEqual(self.e.get_id(), 1)
        self.assertEqual(self.e.get_name(), "Aibek")
        self.assertEqual(self.e.get_position(), "Developer")
        self.assertEqual(self.e.get_salary(), 80000)
        self.assertEqual(self.e.get_hire_date(), "2023-01-10")

    def test_setters(self):
        self.e.set_name("Bakyt")
        self.e.set_position("Team Lead")
        self.e.set_salary(100000)
        self.e.set_hire_date("2022-05-05")
        self.assertEqual((self.e.get_name(), self.e.get_position(),
                          self.e.get_salary(), self.e.get_hire_date()),
                         ("Bakyt", "Team Lead", 100000, "2022-05-05"))

    def test_negative_salary(self):
        with self.assertRaises(ValueError):
            self.e.set_salary(-1)

    def test_default_constructor(self):
        e = Employee()
        self.assertIsNone(e.get_id())
        self.assertIsNone(e.get_name())

    def test_private_fields(self):
        with self.assertRaises(AttributeError):
            _ = self.e.__name

    def test_str(self):
        text = str(self.e)
        for part in ("Id: 1", "Aibek", "Developer", "80,000.00", "2023-01-10"):
            self.assertIn(part, text)


class TestEmployeeDAO(unittest.TestCase):
    def setUp(self):
        # in-memory database: every test starts with an empty table
        self.dao = EmployeeDAO(":memory:")
        self.e1 = Employee(name="Aibek", position="Developer", salary=80000, hire_date="2023-01-10")
        self.e2 = Employee(name="Nurzhan", position="Manager", salary=90000, hire_date="2021-03-01")

    def tearDown(self):
        self.dao.close()

    def test_table_starts_empty(self):
        self.assertEqual(self.dao.get_all(), [])

    def test_insert_returns_id(self):
        id1 = self.dao.insert(self.e1)
        id2 = self.dao.insert(self.e2)
        self.assertEqual((id1, id2), (1, 2))          # auto-increment
        self.assertEqual(self.e1.get_id(), 1)         # id is set on the object

    def test_get_by_id(self):
        new_id = self.dao.insert(self.e1)
        found = self.dao.get_by_id(new_id)
        self.assertEqual(found.get_name(), "Aibek")
        self.assertEqual(found.get_salary(), 80000.0)
        self.assertEqual(found, self.e1)

    def test_get_by_missing_id(self):
        self.assertIsNone(self.dao.get_by_id(999))

    def test_get_all(self):
        self.dao.insert(self.e1)
        self.dao.insert(self.e2)
        names = [e.get_name() for e in self.dao.get_all()]
        self.assertEqual(names, ["Aibek", "Nurzhan"])

    def test_update(self):
        new_id = self.dao.insert(self.e1)
        self.e1.set_position("Senior Developer")
        self.e1.set_salary(120000)
        self.assertEqual(self.dao.update(self.e1), 1)
        updated = self.dao.get_by_id(new_id)
        self.assertEqual(updated.get_position(), "Senior Developer")
        self.assertEqual(updated.get_salary(), 120000.0)

    def test_update_missing(self):
        ghost = Employee(999, "Nobody", "None", 1, "2000-01-01")
        self.assertEqual(self.dao.update(ghost), 0)

    def test_delete(self):
        new_id = self.dao.insert(self.e1)
        self.dao.insert(self.e2)
        self.assertEqual(self.dao.delete(new_id), 1)
        self.assertIsNone(self.dao.get_by_id(new_id))
        self.assertEqual(len(self.dao.get_all()), 1)

    def test_delete_missing(self):
        self.assertEqual(self.dao.delete(999), 0)


if __name__ == "__main__":
    unittest.main()
