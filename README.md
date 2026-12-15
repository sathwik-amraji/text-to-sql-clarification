# \# Text-to-SQL with Clarification Engine


# A Python-based application that converts supported natural language questions into SQL queries, executes them on an SQLite database, and displays results through a command-line interface or Streamlit web application.


# The system also includes a clarification engine that asks users for missing information when they submit vague salary-related questions.


# \## Features


# \- Convert supported English questions into SQL queries.

# \- Generate SQL using predefined rules.

# \- Ask follow-up questions for vague salary requests.

# \- Query employee and sales databases.

# \- Execute SQL queries using SQLite.

# \- Basic read-only query restrictions.

# \- Display results using Pandas.

# \- Interactive Streamlit chat interface.

# \- Command-line interface.

# \- Automated tests.


# \## Technologies Used


# \- Python

# \- SQLite

# \- Pandas

# \- Streamlit

# \- Regular Expressions

# \- Unittest


# \## Project Structure


# &#x20;   text-to-sql-clarification/

# &#x20;   ├── modules/

# &#x20;   │   ├── assistant.py

# &#x20;   │   ├── clarification.py

# &#x20;   │   ├── sql\_generator.py

# &#x20;   │   └── query\_executor.py

# &#x20;   ├── app.py

# &#x20;   ├── streamlit\_app.py

# &#x20;   ├── database.db

# &#x20;   ├── requirements.txt

# &#x20;   ├── README.md

# &#x20;   ├── PROJECT\_NOTES.md

# &#x20;   ├── test\_clarification.py

# &#x20;   ├── test\_query\_executor.py

# &#x20;   └── test\_sql\_generator.py


# \## Installation


# 1\. Clone the repository:


# &#x20;   git clone https://github.com/sathwik-amraji/text-to-sql-clarification.git


# 2\. Open the project folder:


# &#x20;   cd text-to-sql-clarification


# 3\. Create a virtual environment:


# &#x20;   python -m venv .venv


# 4\. Activate the environment (Windows PowerShell):


# &#x20;   .venv\\Scripts\\Activate.ps1


# 5\. Install dependencies:


# &#x20;   pip install -r requirements.txt


# \## Run the Application


# Command-line interface:


# &#x20;   python app.py


# Streamlit web application:


# &#x20;   streamlit run streamlit\_app.py


# \## Example Questions


# \### Employee Queries


# \- Show all employees

# \- Show IT employees

# \- Show employees earning above 40000

# \- Who has the highest salary?

# \- What is the average salary?

# \- Show employees with high salaries


# \### Sales Queries


# \- How many sales records are there?

# \- What is the total sales amount?

# \- What is the average sales?

# \- Show sales by product

# \- Which product has the highest sales?


# \## How It Works


# 1\. User enters a natural language question.

# 2\. The clarification engine checks whether more information is needed.

# 3\. The SQL generator creates a query using predefined rules.

# 4\. The query executor runs the SQL query on SQLite.

# 5\. Pandas processes the output.

# 6\. Results are displayed through the CLI or Streamlit.


# \## Run Tests


# &#x20;   python test\_clarification.py

# &#x20;   python test\_query\_executor.py

# &#x20;   python test\_sql\_generator.py


# \## Current Limitations


# \- SQL generation currently uses predefined rules, not an LLM.

# \- Only supported question patterns are processed.

# \- Clarification currently focuses on salary-related questions.

# \- Query restrictions are basic and are not production-grade security.


# \## Future Improvements


# \- Integration with a free local Large Language Model (LLM).

# \- Support for more complex SQL queries.

# \- Improved natural language understanding.

# \- Additional database support.


# \## Author


# \*\*Sathwik Amraji\*\*


# B.Tech - Artificial Intelligence and Machine Learning
