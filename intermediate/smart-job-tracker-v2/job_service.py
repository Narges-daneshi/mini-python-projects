from database import create_connection, insert_data, get_saved_jobs


def display_jobs(rows):
    """
       Displays saved jobs from the database.
    """
    if rows:
        for row in rows:
            print(
                f"Title: {row['title']} | "
                f"Company: {row['company']} | "
                f"Location: {row['location']}")
    else:
        print("No saved jobs found.")


def process_jobs(jobs):
    """
        Saves new jobs to the database and displays them.
    """
    connection = None
    try:
        connection, cursor = create_connection()
        row_count, new_jobs = insert_data(connection, cursor, jobs)
        if row_count == 0:
            print("All fetched jobs already exist in the database.")
        else:
            print(f"{row_count} new jobs saved successfully.")
            for index, job in enumerate(new_jobs, start=1):
                location = ", ".join(job['locationRestrictions'])
                print(
                    f"{index}. Title: {job['title']} | "
                    f"Company: {job['companyName']} | "
                    f"Location: {location}"
                )

    finally:
        if connection:
            connection.close()


def view_saved_jobs():
    """
      Retrieves and displays all saved jobs.
    """
    connection = None
    try:
        connection, cursor = create_connection()
        rows = get_saved_jobs(cursor)
        display_jobs(rows)

    finally:
        if connection:
            connection.close()
