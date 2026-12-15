
import streamlit as st
from modules.assistant import process_question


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

# Initialize session state
if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Display previous conversation
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
user_question = st.chat_input("Ask your database question...")


if user_question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    # Handle clarification follow-up
    if st.session_state.pending_question is not None:

        if not user_question.isdigit():

            response_message = (
                "Please provide a salary amount, "
                "for example: 40000."
            )

            with st.chat_message("assistant"):
                st.warning(response_message)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response_message
            })

        else:

            combined_question = (
                st.session_state.pending_question
                + " above "
                + user_question
            )

            st.session_state.pending_question = None

            response = process_question(combined_question)

            with st.chat_message("assistant"):

                if response["status"] == "success":

                    st.code(response["sql"], language="sql")
                    st.dataframe(
                        response["data"],
                        use_container_width=True
                    )
                    st.success(response["message"])

                    assistant_message = response["message"]

                else:

                    assistant_message = response["message"]
                    st.warning(assistant_message)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": assistant_message
            })

    else:

        response = process_question(user_question)

        with st.chat_message("assistant"):

            if response["status"] == "clarification":

                st.warning(response["message"])
                st.session_state.pending_question = user_question
                assistant_message = response["message"]

            elif response["status"] == "error":

                st.error(response["message"])
                assistant_message = response["message"]

            else:

                st.subheader("Generated SQL")
                st.code(response["sql"], language="sql")

                st.subheader("Database Results")

                if response["data"].empty:
                    st.info("No matching records found.")
                else:
                    st.dataframe(
                        response["data"],
                        use_container_width=True
                    )

                st.success(response["message"])
                assistant_message = response["message"]

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": assistant_message
        })


# Sidebar
with st.sidebar:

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

    if st.button("Clear conversation"):
        st.session_state.chat_history = []
        st.session_state.pending_question = None
        st.rerun()
