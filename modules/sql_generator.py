
import re


def generate_sql(user_question):

    question = user_question.lower().strip()

    # 1. Sales count
    sales_count_keywords = [
        "how many sales",
        "count sales",
        "number of sales",
        "sales records"
    ]

    if any(word in question for word in sales_count_keywords):
        return "SELECT COUNT(*) AS total_sales_records FROM sales"

    # 2. Employee count
    count_keywords = ["how many", "count", "total number"]

    if any(word in question for word in count_keywords):
        return "SELECT COUNT(*) AS total_employees FROM employees"

    # 3. Highest-selling product
    highest_product_keywords = [
        "highest selling product",
        "highest-selling product",
        "best selling product",
        "best-selling product",
        "product generated the highest sales",
        "product with maximum sales",
        "product with highest revenue"
    ]

    if any(word in question for word in highest_product_keywords):
        return """
        SELECT product, SUM(amount) AS total_sales
        FROM sales
        GROUP BY product
        ORDER BY total_sales DESC
        LIMIT 1
        """

    # 4. Product-wise sales
    product_sales_keywords = [
        "sales by product",
        "product wise sales",
        "sales for each product",
        "sales of every product",
        "total sales for each product"
    ]

    if any(word in question for word in product_sales_keywords):
        return """
        SELECT product, SUM(amount) AS total_sales
        FROM sales
        GROUP BY product
        ORDER BY total_sales DESC
        """

    # 5. Average sales
    average_sales_keywords = [
        "average sales",
        "average sales amount",
        "average revenue",
        "average sale amount"
    ]

    if any(word in question for word in average_sales_keywords):
        return "SELECT AVG(amount) AS average_sales FROM sales"

    # 6. Total sales
    total_sales_keywords = [
        "total sales",
        "total sales amount",
        "total revenue",
        "sum of sales",
        "sales amount"
    ]

    if any(word in question for word in total_sales_keywords):
        return "SELECT SUM(amount) AS total_sales FROM sales"

    # 7. Average salary
    average_keywords = [
        "average salary",
        "mean salary",
        "average employee salary"
    ]

    if any(word in question for word in average_keywords):
        return "SELECT AVG(salary) AS average_salary FROM employees"

    # 8. Highest salary
    highest_keywords = [
        "highest salary",
        "maximum salary",
        "max salary",
        "highest paid"
    ]

    if any(word in question for word in highest_keywords):
        return """
        SELECT name, department, salary
        FROM employees
        WHERE salary = (SELECT MAX(salary) FROM employees)
        """

    # 9. Lowest salary
    lowest_keywords = [
        "lowest salary",
        "minimum salary",
        "min salary",
        "lowest paid"
    ]

    if any(word in question for word in lowest_keywords):
        return """
        SELECT name, department, salary
        FROM employees
        WHERE salary = (SELECT MIN(salary) FROM employees)
        """

    # 10. Check employee-related questions
    if "employee" not in question and "staff" not in question:
        return "NEEDS_CLARIFICATION"

    # 11. Sort employees by salary
    if "salary" in question:

        if any(word in question for word in [
            "highest to lowest",
            "descending",
            "descending order",
            "high to low"
        ]):
            return "SELECT * FROM employees ORDER BY salary DESC"

        if any(word in question for word in [
            "lowest to highest",
            "ascending",
            "ascending order",
            "low to high"
        ]):
            return "SELECT * FROM employees ORDER BY salary ASC"

    conditions = []

    # 12. Salary greater than a specified amount
    match = re.search(
        r"(?:above|over|greater than|more than)\s+"
        r"(?:rs\.?|inr|₹)?\s*(\d[\d,]*)",
        question
    )

    if match:
        salary = int(match.group(1).replace(",", ""))
        conditions.append(f"salary > {salary}")

    # 13. Salary less than a specified amount
    else:
        match = re.search(
            r"(?:below|under|less than)\s+"
            r"(?:rs\.?|inr|₹)?\s*(\d[\d,]*)",
            question
        )

        if match:
            salary = int(match.group(1).replace(",", ""))
            conditions.append(f"salary < {salary}")

    # 14. Department filtering
    departments = ["IT", "HR", "Sales", "Finance"]

    for department in departments:
        pattern = r"\b" + re.escape(department.lower()) + r"\b"

        if re.search(pattern, question):
            conditions.append(f"department = '{department}'")
            break

    # 15. City filtering
    cities = ["Hyderabad", "Bangalore", "Chennai", "Mumbai"]

    for city in cities:
        pattern = r"\b" + re.escape(city.lower()) + r"\b"

        if re.search(pattern, question):
            conditions.append(f"city = '{city}'")
            break

    # 16. Build employee SQL query
    sql = "SELECT * FROM employees"

    if conditions:
        sql += " WHERE " + " AND ".join(conditions)

    return sql
