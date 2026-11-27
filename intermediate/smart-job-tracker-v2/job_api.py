import requests
import time


def fetch_jobs(keywords):
    """
    Fetches entry-level jobs from the Himalayas API.

    Makes up to three attempts to fetch jobs.

    Args:
        keywords: A list of search keywords.

    Returns:
        A list of validated job dictionaries.

    Raises:
        ValueError: If the API response has an invalid structure.
        requests.exceptions.RequestException: If the request fails.
    """
    last_error = None
    url = "https://himalayas.app/jobs/api/search"
    for attempt in range(3):
        try:
            response = requests.get(url,
            params={
                "q": " ".join(keywords),
                "seniority": "Entry-level",
                "sort": "recent"
            },
            timeout=10)
            response.raise_for_status()
            data = response.json()
            if (not isinstance(data, dict)
                or "jobs" not in data or
                not isinstance(data['jobs'], list)
                ):
                raise ValueError("Invalid API response format.")

            if not all(
                    isinstance(job, dict)
                    and "guid" in job
                    and isinstance(job['guid'], str)
                    and job['guid'].strip()
                    and "title" in job
                    and isinstance(job['title'], str)
                    and job['title'].strip()
                    and "seniority" in job
                    and isinstance(job['seniority'], list)
                    and all(isinstance(item, str) for item in job['seniority'])
                    and "locationRestrictions" in job
                    and isinstance(job['locationRestrictions'], list)
                    and all(isinstance(item, str) for item in job['locationRestrictions'])
                    and "companyName" in job
                    and isinstance(job['companyName'], str)
                    and job['companyName'].strip()
                    for job in data['jobs']
            ):
                raise ValueError(
                    "Invalid job data: one or more required fields are missing or invalid."
                )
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
