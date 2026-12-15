
import re

from modules.clarification import check_clarification
from modules.sql_generator import generate_sql
from modules.query_executor import execute_query


def process_question(user_question):

    if not user_question or not user_question.strip():
        return "Please enter a valid question."

    clarification = check_clarification(user_question)

    if clarification["needs_clarification"]:
        return clarification["question"]

    sql_query = generate_sql(user_question)

    if not sql_query or sql_query == "NEEDS_CLARIFICATION":
        return "I need more information to answer that question."

    print("\nGenerated SQL:")
    print(sql_query)

    try:
        result = execute_query(sql_query)

        if result.empty:
            return "No matching records found."

        return result

    except (ValueError, RuntimeError, FileNotFoundError) as error:
        return f"Error: {error}"


def main():

    print("===== TEXT TO SQL WITH CLARIFICATION ENGINE =====")

    pending_question = None

    while True:

        user_question = input(
            "\nAsk your database question (type exit to quit): "
        )

        if user_question.lower().strip() == "exit":
            print("Thank you for using our system!")
            break

        print("\nProcessing your question...")

        if pending_question is not None:

            # Check whether follow-up contains a number
            has_amount = re.search(r"\d+", user_question)

            if not has_amount:
                print("\nAI Response:")
                print(
                    "Please provide a salary amount, "
                    "for example: above 40000 or below 35000."
                )
                continue

            combined_question = pending_question + " " + user_question

            response = process_question(combined_question)

            pending_question = None

        else:

            clarification = check_clarification(user_question)

            if clarification["needs_clarification"]:
                pending_question = user_question

            response = process_question(user_question)

        print("\nAI Response:")

        if isinstance(response, str):
            print(response)
        else:
            print(response.to_string(index=False))


if __name__ == "__main__":
    main()

