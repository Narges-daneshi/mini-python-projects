import requests
import json
import time


def get_search_query():
    """
        Gets three non-empty search keywords from the user.

        Returns:
            A list of three keywords.
    """
    keywords = []
    print("Please add 3 keywords for search:")

    while len(keywords) < 3:
        keyword = input(f"Keyword{len(keywords) + 1}: ").strip()

        if not keyword:
            print("Keyword must not be empty.")
            continue

        keywords.append(keyword)

    return keywords


def fetch_jobs(keywords):
    """
      Fetches entry-level jobs from the Himalayas API.

      Makes up to three attempts to fetch jobs.

      Args:
          keywords: A list of search keywords.

      Returns:
          A list of fetched jobs.
    """
    last_error = None
    url = "https://himalayas.app/jobs/api/search"
    for attempt in range(3):
        try:
            response = requests.get(url,
                                    params={"q": " ".join(keywords),
                                            "seniority": "Entry-level",
                                            "sort": "recent"}, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data['jobs']

        except requests.exceptions.HTTPError as e:
            if 400 <= e.response.status_code < 500:
                raise
            if e.response.status_code >= 500:
                last_error = e

        except requests.exceptions.JSONDecodeError:
            raise

        except requests.exceptions.RequestException as e:
            last_error = e

        if attempt < 2:
            time.sleep(2 ** attempt)

    raise requests.exceptions.RequestException(
        "Failed to fetch jobs after 3 attempts.") from last_error


def filter_new_jobs(old_jobs, new_jobs):
    """
       Filters out jobs that have already been saved.

       Args:
           old_jobs: Previously saved jobs.
           new_jobs: Newly fetched jobs.

       Returns:
           A list of unique new jobs.
    """
    seen_guids = {job["guid"] for job in old_jobs}
    unique_new_jobs = []
    for new_job in new_jobs:
        if new_job['guid'] not in seen_guids:
            seen_guids.add(new_job['guid'])
            unique_new_jobs.append(new_job)

    return unique_new_jobs


def read_file(filename):
    """
       Reads and validates previously saved jobs from a JSON file.

       Args:
           filename: The path to the JSON file.

       Returns:
           A list of saved jobs, or an empty list if the file does not exist.

       Raises:
           ValueError: If the file contains invalid data.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            old_jobs = json.load(file)

        if not isinstance(old_jobs, list):
            raise ValueError("Invalid data format: expected a list.")
        if not all(
            isinstance(job, dict)
            and "guid" in job
            and isinstance(job['guid'], str)
            and job['guid'].strip()
            for job in old_jobs
        ):
            raise ValueError(
                "Each job must be a dictionary with a valid guid."
            )

    except FileNotFoundError:
        old_jobs = []
    return old_jobs


def save_jobs(old_jobs, unique_new_jobs, filename):
    """
      Saves previously stored jobs and new unique jobs to a JSON file.

      Args:
          old_jobs: Previously saved jobs.
          unique_new_jobs: Newly fetched unique jobs.
          filename: The path to the JSON file.
    """
    complete_jobs = old_jobs + unique_new_jobs
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(complete_jobs, file, indent=4)


def display_jobs(unique_new_jobs):
    """
       Displays newly fetched jobs in the terminal.

       Args:
           unique_new_jobs: A list of new jobs to display.
    """
    print()
    for index, job in enumerate(unique_new_jobs, start=1):
        print(f"{index}. Title: {job['title']}")
        print(f"Seniority: {job['seniority']}")
        print(f"Location: {job['locationRestrictions']}")
        print(f"Company name: {job['companyName']}")
        print("-" * 40)


filename = "jobs.json"


def main():
    keywords = get_search_query()
    try:
        jobs = fetch_jobs(keywords)

    except requests.exceptions.JSONDecodeError:
        print("Invalid JSON response from API.")
        return

    except requests.exceptions.RequestException:
        print("Failed to fetch jobs. Please try again.")
        return

    if not jobs:
        print("The API returned no jobs.")
    else:
        try:
            old_jobs = read_file(filename)

        except ValueError as e:
            print(f"Invalid jobs file: {e}")
            return

        unique_new_jobs = filter_new_jobs(old_jobs, jobs)
        if not unique_new_jobs:
            print("All fetched jobs have already been saved.")

        else:
            save_jobs(old_jobs, unique_new_jobs, filename)
            display_jobs(unique_new_jobs)


if __name__ == "__main__":
    main()
