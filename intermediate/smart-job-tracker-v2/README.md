# Smart Job Tracker V2 💼

A modular command-line application for searching entry-level job opportunities using the [Himalayas Jobs API](https://himalayas.app/jobs/api/search), filtering duplicate listings, and storing job data in an SQLite database.

Version 2 builds upon the first version by introducing a modular architecture and replacing JSON file storage with a relational database.

## Features

- **Job Search:** Search for entry-level job opportunities using three keywords.
- **API Integration:** Fetch job listings from the Himalayas Jobs API.
- **Retry Mechanism:** Automatically retries failed requests up to three times using exponential backoff.
- **HTTP Error Handling:** Handles HTTP errors and distinguishes between client-side (4xx) and server-side (5xx) responses.
- **API Response Validation:** Validates the structure and data types of API responses before processing them.
- **Duplicate Detection:** Uses unique job GUIDs to prevent duplicate records.
- **SQLite Database:** Stores job listings in a local SQLite database.
- **Database Transactions:** Uses transactions to manage database insertions.
- **Saved Jobs:** View all previously stored job listings.
- **Modular Architecture:** Separates application logic into dedicated Python modules.

## What's New in V2?

V2 introduces several improvements over the first version:

| Feature | V1 | V2 |
|---|---|---|
| Architecture | Single Python file | Multiple specialized modules |
| Data Storage | JSON file | SQLite database |
| Duplicate Detection | Python-based filtering | Database-level uniqueness constraint |
| Data Persistence | JSON file operations | SQL queries and database transactions |
| API Validation | Basic response handling | Structured response and job data validation |
| Application Structure | Monolithic | Modular and organized |

### Key Improvements

**1. Modular Architecture**

The application is divided into separate modules based on their responsibilities:

- `main.py`: Handles the application menu, user input, and program execution.
- `job_api.py`: Handles API requests, retries, HTTP errors, and response validation.
- `database.py`: Manages database connections, table creation, data insertion, and data retrieval.
- `job_service.py`: Coordinates database operations and handles job display and processing.

This structure improves code organization, readability, and maintainability.

**2. SQLite Integration**

Instead of storing job listings in a JSON file, V2 uses SQLite for persistent data storage.

The application automatically creates the database and its required table if they do not already exist.

A unique constraint on the `guid` column prevents duplicate job listings from being inserted.

**3. Improved Data Validation**

Before processing API responses, the application checks:

- The overall response structure.
- The existence and type of the `jobs` field.
- The structure of individual job records.
- The presence and validity of required fields.

This helps prevent invalid API data from reaching the database.

**4. Database Transactions**

Database insertions are managed using SQLite transactions to ensure that a group of database operations is handled consistently.

## Technologies

- Python 3
- Requests
- SQLite
- SQL

## Project Structure

```text
smart-job-tracker-v2/
│
├── main.py
├── job_api.py
├── job_service.py
├── database.py
├── requirements.txt
└── README.md
```

The `jobs.db` database file is generated automatically when the application runs for the first time.

## Installation

**1. Clone the repository:**

```bash
git clone https://github.com/Narges-daneshi/mini_python_projects.git
```

**2. Navigate to the project directory:**

```bash
cd mini_python_projects/intermediate/smart-job-tracker-v2
```

**3. Install the required dependency:**

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

The main menu provides two options:

```text
1. View saved jobs
2. Search for new jobs
```

- Select **1** to display all previously saved job listings.
- Select **2** to search for new job opportunities by entering three keywords.

New job listings are automatically saved to the SQLite database. Existing listings are ignored based on their unique GUID.

## Future Improvements

- Add advanced job search filters.
- Introduce additional job tracking features.
- Improve job search and management capabilities.

---

**Smart Job Tracker V2** is part of my `mini_python_projects` repository, documenting my journey from Python fundamentals toward Data Science and Artificial Intelligence.
