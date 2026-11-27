import requests
from job_api import fetch_jobs
from job_service import process_jobs, view_saved_jobs
from database import create_connection, create_table


def get_search_query():
    """
        Gets three non-empty search keywords from the user.

        Returns:
            A list of three keywords.
    """
    keywords = []
    print("Please add 3 keywords for search:")

    while len(keywords) < 3:
        keyword = input(f"Keyword {len(keywords) + 1}: ").strip()

        if not keyword:
            print("Keyword must not be empty.")
            continue

        keywords.append(keyword)

    return keywords


def main():
    """
    Initializes the database and runs the main menu.
    """
    connection, cursor = create_connection()

    try:
        create_table(cursor)
    finally:
        connection.close()

    print(
        "1. View saved jobs\n"
        "2. Search for new jobs"
    )
    try:
        chosen_option = int(input("Please select a number: "))
    except ValueError:
        print("You must enter a number")
        return

    if chosen_option == 1:
        view_saved_jobs()

    elif chosen_option == 2:
        keywords = get_search_query()
        try:
            jobs = fetch_jobs(keywords)

        except requests.exceptions.JSONDecodeError:
            print("The API returned invalid JSON.")
            return
        except requests.exceptions.RequestException:
            print("Failed to connect to the API.")
            return
        except ValueError as e:
            print(f"Invalid API response: {e}")
            return

        if not jobs:
            print("No jobs found.")
        else:
            process_jobs(jobs)

    else:
        print("You must choose 1 or 2")


if __name__ == "__main__":
    main()
