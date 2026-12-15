import re


def check_clarification(user_question):

    question = user_question.lower().strip()

    high_salary_words = [
        "high salary",
        "high salaries",
        "well paid",
        "well-paid",
        "good salary",
        "good salaries"
    ]

    low_salary_words = [
        "low salary",
        "low salaries",
        "poorly paid",
        "poorly-paid"
    ]

    salary_patterns = [
        r"(?:salary|salaries|earning|earnings|paid)"
        r"\s*(?:of|is|are|above|below|over|under|greater than|less than)?"
        r"\s*(?:rs\.?|inr)?\s*[\d,]+",

        r"(?:above|below|over|under|greater than|less than)"
        r"\s*(?:rs\.?|inr)?\s*[\d,]+"
    ]

    has_salary_amount = any(
        re.search(pattern, question)
        for pattern in salary_patterns
    )

    is_high_salary = any(
        word in question for word in high_salary_words
    )

    is_low_salary = any(
        word in question for word in low_salary_words
    )

    comparison = None

    if is_high_salary:
        comparison = "above"

    elif is_low_salary:
        comparison = "below"

    if (is_high_salary or is_low_salary) and not has_salary_amount:
        return {
            "needs_clarification": True,
            "question": (
                "What salary amount should I consider? "
                "Please specify an amount, for example 40000."
            ),
            "comparison": comparison
        }

    return {
        "needs_clarification": False,
        "question": None,
        "comparison": comparison
    }
