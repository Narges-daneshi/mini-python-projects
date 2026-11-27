import sqlite3
from pathlib import Path


def create_connection():
    """
        Creates a connection to the SQLite database.

        Returns:
            A tuple containing the database connection and cursor.
    """
    db_path = Path(__file__).resolve().parent / "jobs.db"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    return connection, cursor


def create_table(cursor):
    """
    Creates the jobs table if it does not already exist.
    """
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS job"
        " (id INTEGER PRIMARY KEY,guid TEXT UNIQUE NOT NULL,"
        "title TEXT ,seniority TEXT ,location TEXT,company TEXT)")


def insert_data(connection, cursor, jobs):
    """
    Inserts new jobs into the database, ignoring duplicate GUIDs.

    Returns:
        A tuple containing the number of inserted jobs
        and a list of newly inserted job dictionaries.
    """
    new_jobs = []
    with connection:
        for job in jobs:
            job_data = (
                job['guid'],
                job['title'],
                " ".join(job['seniority']),
                " ".join(job['locationRestrictions']),
                job['companyName']
            )
            cursor.execute(
                "INSERT OR IGNORE INTO job"
                " (guid,title,seniority,location,company) VALUES (?,?,?,?,?)",
                job_data)
            if cursor.rowcount == 1:
                new_jobs.append(job)

    return len(new_jobs), new_jobs


def get_saved_jobs(cursor):
    """
       Retrieves all saved jobs ordered by their insertion ID.

       Returns:
           A list of database rows.
    """
    cursor.execute("SELECT * FROM job ORDER BY id ASC")
    rows = cursor.fetchall()

    return rows
