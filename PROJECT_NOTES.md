# Text-to-SQL with Clarification Engine

## 1. Project Goal

Build an application that converts questions written in simple English into SQL queries, asks clarification questions when the user's request is ambiguous, executes queries against a database, and displays results.

## 2. Technologies

- Python – Main programming language
- SQLite – Database storage
- SQL – Data retrieval
- Pandas – Displaying query results
- Streamlit – Web interface
- Git – Version control
- GitHub – Online project repository

## 3. Completed Work

### Environment Setup
- Installed and verified Python and Git.
- Created the project folder and virtual environment.
- Configured the development environment in VS Code.

### Database Creation
- Created SQLite database.
- Added employees and sales tables.
- Inserted sample records.

### SQL Generation
- Implemented natural-language question processing.
- Added rules-based SQL generation.
- Supported employee and sales-related queries.

### Clarification Engine
- Implemented clarification for ambiguous salary requests.
- Added multi-turn clarification in the CLI application.

### Query Execution
- Implemented SQLite query execution.
- Displayed results using Pandas DataFrames.

### Streamlit Interface
- Created a browser-based interface.
- Added example questions.
- Displayed generated SQL and query results.

### GitHub
- Initialized Git.
- Created the first commit.
- Connected the local project to GitHub.
- Uploaded the project repository.

## 4. Current Status

The basic Text-to-SQL application is working with a rules-based SQL generator.

LLM integration is not yet implemented.

## 5. Future Improvements

- Improve natural-language understanding.
- Expand clarification handling.
- Strengthen SQL validation and security.
- Explore free local LLM integration.
- Improve the user interface.
- Add more test cases.
