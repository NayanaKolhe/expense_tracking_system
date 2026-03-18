import os
import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger


logger = setup_logger('db_helper')


def _get_db_config():
    """Load DB connection settings from environment with sensible defaults."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "expense_manager"),
    }


@contextmanager
def get_db_cursor(commit=False):
    config = _get_db_config()

    try:
        connection = mysql.connector.connect(**config)
    except mysql.connector.Error as exc:
        logger.exception("Unable to connect to the database")
        raise RuntimeError(
            "Database connection failed. Verify MySQL is running and DB credentials (DB_USER/DB_PASSWORD/DB_HOST/DB_NAME) are correct."
        ) from exc

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    cursor.close()
    connection.close()


# User-related functions
def create_user(username, password_hash, email=None):
    logger.info(f"Creating user: {username}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO users (username, password_hash, email) VALUES (%s, %s, %s)",
            (username, password_hash, email)
        )
        return cursor.lastrowid


def get_user_by_username(username):
    logger.info(f"Fetching user by username: {username}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        return cursor.fetchone()


# Expense functions (updated to include user_id)
def fetch_expenses_for_date(expense_date, user_id):
    logger.info(f"fetch_expenses_for_date called with {expense_date} for user {user_id}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT id, expense_date, amount, category, notes FROM expenses WHERE expense_date = %s AND user_id = %s", (expense_date, user_id))
        expenses = cursor.fetchall()
        return expenses


def delete_expenses_for_date(expense_date, user_id):
    logger.info(f"delete_expenses_for_date called with {expense_date} for user {user_id}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s AND user_id = %s", (expense_date, user_id))


def insert_expense(expense_date, amount, category, notes, user_id):
    logger.info(f"insert_expense called with date: {expense_date}, amount: {amount}, category: {category}, notes: {notes} for user {user_id}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes, user_id) VALUES (%s, %s, %s, %s, %s)",
            (expense_date, amount, category, notes, user_id)
        )


def fetch_all_expenses(user_id):
    logger.info(f"fetch_all_expenses called for user {user_id}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT id, expense_date, amount, category, notes FROM expenses WHERE user_id = %s ORDER BY expense_date DESC", (user_id,))
        return cursor.fetchall()


def fetch_expense_by_id(expense_id, user_id):
    with get_db_cursor() as cursor:
        cursor.execute("SELECT id, expense_date, amount, category, notes FROM expenses WHERE id = %s AND user_id = %s", (expense_id, user_id))
        return cursor.fetchone()


def update_expense(expense_id, expense_date, amount, category, notes, user_id):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE expenses SET expense_date = %s, amount = %s, category = %s, notes = %s WHERE id = %s AND user_id = %s",
            (expense_date, amount, category, notes, expense_id, user_id)
        )


def delete_expense(expense_id, user_id):
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE id = %s AND user_id = %s", (expense_id, user_id))


def fetch_expense_summary(start_date, end_date, user_id):
    logger.info(f"fetch_expense_summary called with start: {start_date} end: {end_date} for user {user_id}")
    with get_db_cursor() as cursor:
        cursor.execute(
            '''SELECT category, SUM(amount) as total 
               FROM expenses WHERE expense_date
               BETWEEN %s and %s AND user_id = %s
               GROUP BY category;''',
            (start_date, end_date, user_id)
        )
        data = cursor.fetchall()
        return data


if __name__ == "__main__":
    expenses = fetch_expenses_for_date("2024-09-30", user_id=1)
    print(expenses)
    summary = fetch_expense_summary("2024-08-01", "2024-08-05", user_id=1)
    for record in summary:
        print(record)
