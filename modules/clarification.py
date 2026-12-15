

import re


def check_clarification(user_question):

    question = user_question.lower()

    # Identify vague salary-related expressions
    vague_salary_words = [
        "high salary",
        "good salary",
        "low salary",
        "high salaries",
        "good salaries",
        "low salaries",
        "well paid",
        "poorly paid"
    ]

    # Identify salary amounts and comparisons
    salary_patterns = [
        r"(?:salary|salaries|earning|earnings|paid)"
        r"\s*(?:of|is|are|above|below|over|under|greater than|less than)?"
        r"\s*(?:rs\.?|inr|₹)?\s*\d+",

        r"(?:above|below|over|under|greater than|less than)"
        r"\s*(?:rs\.?|inr|₹)?\s*\d+"
    ]

    has_salary_amount = any(
        re.search(pattern, question)
        for pattern in salary_patterns
    )

    is_vague_salary = any(
        word in question
        for word in vague_salary_words
    )

    # Ask for clarification if salary requirement is vague
    if is_vague_salary and not has_salary_amount:

        return {
            "needs_clarification": True,
            "question": (
                "What salary amount should I consider? "
                "Please specify a salary amount, "
                "for example ₹40000."
            )
        }

    # No clarification required
    return {
        "needs_clarification": False,
        "question": None
    }
