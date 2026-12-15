
import streamlit as st

from modules.clarification import check_clarification
from modules.sql_generator import generate_sql
from modules.query_executor import execute_query


st.set_page_config(
    page_title="Text-to-SQL Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Text-to-SQL with Clarification Engine")

st.write(
    "Ask questions about employee and sales databases "
    "using simple English."
)

st.info(
    "Example: Show IT employees earning above 40000 "
    "or Show sales by product"
)

with st.form("question_form"):

    user_question = st.text_input(
        "Enter your database question:"
    )

    submit = st.form_submit_button("Generate Results")

if submit:

    if not user_question.strip():
        st.warning("Please enter a question.")

    else:

        clarification = check_clarification(user_question)

        if clarification["needs_clarification"]:

            st.warning(clarification["question"])

        else:

            sql_query = generate_sql(user_question)

            if not sql_query or sql_query == "NEEDS_CLARIFICATION":

                st.warning(
                    "Please provide a clearer question "
                    "about employees or sales."
                )

            else:

                st.subheader("Generated SQL")
                st.code(sql_query, language="sql")

                try:

                    result = execute_query(sql_query)

                    st.subheader("Database Results")

                    if result.empty:
                        st.info("No matching records found.")

                    else:
                        st.dataframe(
                            result,
                            use_container_width=True
                        )

                        st.success(
                            f"Found {len(result)} records!"
                        )

                except Exception as error:

                    st.error(f"Query error: {error}")


st.divider()

st.subheader("Try These Questions")

st.markdown("""
**Employee queries**
- Show all employees
- Show IT employees
- Show employees earning above 40000
- Who has the highest salary?
- What is the average salary?

**Sales queries**
- How many sales records are there?
- What is the total sales amount?
- What is the average sales?
- Show sales by product
- Which product has the highest sales?
""")
