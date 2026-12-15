
from modules.sql_generator import generate_sql

questions = [
    "Show all employees",
    "Show employees earning above 40000",
    "Show employees earning below 40000",
    "Show IT employees"
]

for question in questions:

    print("\nQuestion:", question)

    result = generate_sql(question)

    print("Generated SQL:", result)
