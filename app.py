
from modules.assistant import process_question


def main():

    print("===== TEXT TO SQL WITH CLARIFICATION ENGINE =====")
    print("Type 'exit' to quit.")

    pending_question = None
    pending_comparison = None

    while True:

        user_question = input(
            "\nAsk your database question: "
        ).strip()

        if user_question.lower() == "exit":
            print("Thank you for using our system!")
            break

        if not user_question:
            print("Please enter a valid question.")
            continue

        # Handle salary clarification follow-up
        if pending_question is not None:

            if not user_question.isdigit():
                print("Please enter a valid salary amount, for example 40000.")
                continue

            combined_question = (
                pending_question
                + " "
                + pending_comparison
                + " "
                + user_question
            )

            pending_question = None
            pending_comparison = None

            response = process_question(combined_question)

        else:

            response = process_question(user_question)

            if (
                response["status"] == "clarification"
                and response.get("comparison") is not None
            ):
                pending_question = user_question
                pending_comparison = response["comparison"]

        print("\nAI Response:")

        if response["status"] == "clarification":
            print(response["message"])

        elif response["status"] == "error":
            print(response["message"])

        elif response["status"] == "success":

            print("\nGenerated SQL:")
            print(response["sql"])

            print("\nDatabase Results:")
            print(response["message"])

            if not response["data"].empty:
                print(response["data"].to_string(index=False))


if __name__ == "__main__":
    main()
