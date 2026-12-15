
from modules.query_executor import execute_query

print("Testing IT department employees...")

result = execute_query(
    "SELECT * FROM employees WHERE department = 'IT'"
)

print(result)

print("Query executed successfully!")

