
# Text-to-SQL with Clarification Engine

## Project Overview

Text-to-SQL with Clarification Engine is a Python-based application that allows users to interact with a database using natural language questions.

The system converts supported English questions into SQL queries, executes them on an SQLite database, and displays the results through a Streamlit web interface.

When users ask vague salary-related questions, the system requests additional information before generating a query.

## Features

- Natural language database queries
- Automatic SQL query generation using predefined rules
- Clarification for vague salary questions
- Employee database operations
- Sales data analysis
- SQL query execution using SQLite
- Interactive Streamlit web interface
- Tabular display of query results

## Technologies Used

- Python
- SQLite
- Pandas
- Streamlit
- Regular Expressions

## Project Structure

text-to-sql-clarification/
│
├── modules/
│   ├── clarification.py
│   ├── sql_generator.py
│   └── query_executor.py
│
├── app.py
├── streamlit_app.py
├── database.py
├── database.db
├── requirements.txt
└── README.md

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

   cd text-to-sql-clarification

3. Create a virtual environment:

   python -m venv .venv

4. Activate the virtual environment:

   Windows:
   .venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

## Run the Application

Start the Streamlit application:

   streamlit run streamlit_app.py

The application will open in your browser.

## Example Questions

### Employee Queries

- Show all employees
- Show IT employees
- Show employees earning above 40000
- Who has the highest salary?
- What is the average salary?

### Sales Queries

- How many sales records are there?
- What is the total sales amount?
- Show sales by product
- Which product has the highest sales?

## How It Works

1. User enters a natural language question.
2. Clarification module checks whether additional information is needed.
3. SQL generator creates a query using predefined rules.
4. Query executor runs the SQL query on SQLite.
5. Pandas processes the output.
6. Streamlit displays the results.

## Future Improvements

- Integration with a local Large Language Model (LLM)
- Support for more complex SQL queries
- Improved natural language understanding
- Additional database support

## Author

Sathwik Amraji

B.Tech - Artificial Intelligence and Machine Learning
