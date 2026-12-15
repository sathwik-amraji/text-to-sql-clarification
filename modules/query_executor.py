
import sqlite3
import pandas as pd
from pathlib import Path


# Locate the main project database
DATABASE_PATH = (
    Path(__file__).resolve().parent.parent / "database.db"
)


def execute_query(sql_query):

    # 1. Validate empty query
    if not sql_query or not sql_query.strip():
        raise ValueError("SQL query cannot be empty.")

    sql_query = sql_query.strip()

    # 2. Allow only SELECT queries
    if not sql_query.upper().startswith("SELECT"):
        raise ValueError("Only SELECT queries are allowed.")

    # 3. Prevent multiple SQL statements
    cleaned_query = sql_query.rstrip(";").strip()

    if ";" in cleaned_query:
        raise ValueError("Multiple SQL statements are not allowed.")

    # 4. Check database availability
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_PATH}"
        )

    # 5. Connect in read-only mode
    connection = sqlite3.connect(
        f"file:{DATABASE_PATH.as_posix()}?mode=ro",
        uri=True
    )

    try:

        cursor = connection.cursor()

        # 6. Execute SQL query
        cursor.execute(cleaned_query)

        # 7. Fetch results
        rows = cursor.fetchall()

        # 8. Get column names
        columns = [
            description[0]
            for description in cursor.description
        ]

        # 9. Convert results into DataFrame
        result = pd.DataFrame(rows, columns=columns)

        return result

    except sqlite3.Error as error:

        raise RuntimeError(
            f"Database execution failed: {error}"
        ) from error

    finally:

        connection.close()

