import unittest
from modules.query_executor import execute_query


class TestQueryExecutor(unittest.TestCase):

    def test_valid_select_query(self):
        result = execute_query("SELECT * FROM employees")
        self.assertFalse(result.empty)

    def test_insert_is_blocked(self):
        with self.assertRaises(ValueError):
            execute_query(
                "INSERT INTO employees VALUES (6, 'Test', 'IT', 30000, 'Hyderabad')"
            )

    def test_delete_is_blocked(self):
        with self.assertRaises(ValueError):
            execute_query("DELETE FROM employees")

    def test_drop_is_blocked(self):
        with self.assertRaises(ValueError):
            execute_query("DROP TABLE employees")

    def test_multiple_statements_are_blocked(self):
        with self.assertRaises(ValueError):
            execute_query("SELECT * FROM employees; DELETE FROM employees")

    def test_empty_query_is_blocked(self):
        with self.assertRaises(ValueError):
            execute_query("")

    def test_invalid_sql_is_handled(self):
        with self.assertRaises(Exception):
            execute_query("SELECT * FROM unknown_table")


if __name__ == "__main__":
    unittest.main()