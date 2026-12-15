from modules.clarification import check_clarification
from modules.sql_generator import generate_sql
from modules.query_executor import execute_query


def process_question(user_question):

    if not user_question or not user_question.strip():
        return {
            "status": "error",
            "message": "Please enter a valid question."
        }

    # Step 1: Check clarification
    clarification = check_clarification(user_question)

    if clarification["needs_clarification"]:
        return {
            "status": "clarification",
            "message": clarification["question"],
            "comparison": clarification["comparison"]
        }

    # Step 2: Generate SQL
    sql_query = generate_sql(user_question)

    if not sql_query or sql_query == "NEEDS_CLARIFICATION":
        return {
            "status": "clarification",
            "message": "I need more information to answer that question."
        }

    # Step 3: Execute SQL
    try:
        result = execute_query(sql_query)

        return {
            "status": "success",
            "sql": sql_query,
            "data": result,
            "message": (
                "No matching records found."
                if result.empty
                else f"Found {len(result)} records!"
            )
        }

    except (ValueError, RuntimeError, FileNotFoundError) as error:
        return {
            "status": "error",
            "message": str(error)
        }