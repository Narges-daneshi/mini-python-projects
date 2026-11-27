# Smart Job Tracker V1 💼

A command-line application that searches for entry-level job opportunities using the [Himalayas Jobs API](https://himalayas.app/), filters out previously saved listings, and stores new jobs in a JSON file.

## Features

- **Keyword-based Search:** Accepts three non-empty search keywords from the user.
- **API Integration:** Fetches recent entry-level job listings using the Himalayas Jobs API.
- **Request Retry Mechanism:** Makes up to three attempts when requests fail, using exponential backoff.
- **HTTP Error Handling:** Stops retrying for client-side errors (4xx) and retries server-side errors (5xx).
- **JSON Processing:** Parses API responses and handles invalid JSON.
- **Duplicate Detection:** Uses job GUIDs to identify and filter out previously saved listings.
- **Data Validation:** Validates the structure and GUID values of previously saved JSON data.
- **Data Persistence:** Stores new job listings alongside previously saved jobs in `jobs.json`.
- **Job Display:** Displays newly discovered job listings in the terminal.

## Technologies Used

- Python 3
- Requests
- JSON
- Himalayas Jobs API

## Project Structure

```text
smart-job-tracker-v1/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Narges-daneshi/mini_python_projects.git
   ```

2. Navigate to the project directory:

   ```bash
   cd mini_python_projects/intermediate/smart-job-tracker-v1
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:

```bash
python main.py
```

Enter three search keywords when prompted.

The application fetches matching entry-level jobs, checks for duplicates, saves new listings to `jobs.json`, and displays them in the terminal.

**Note:** The `jobs.json` file is created automatically after the first successful search. It stores previously retrieved job listings to prevent duplicates in future searches.

## Future Improvements

- Add more advanced search filters.
- Improve API response validation.
- Introduce additional job-tracking features.
