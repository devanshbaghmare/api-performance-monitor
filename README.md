
# API Performance Monitor

A Python Flask web application that monitors API availability, HTTP status codes, and response time.

## Features

- Test any HTTP or HTTPS API endpoint
- Measure API response time in milliseconds
- Display HTTP status codes
- Handle connection errors and failed requests
- Store API test history using SQLite
- Display the latest 10 API tests
- Responsive web dashboard

## Technologies Used

- Python
- Flask
- Requests
- SQLite
- HTML
- CSS

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

   cd "API Performance Monitor"

3. Install dependencies:

   pip install -r requirements.txt

4. Run the application:

   python app.py

5. Open in your browser:

   http://127.0.0.1:5000

## Project Structure

API Performance Monitor/
- app.py
- monitor.py
- test_monitor.py
- requirements.txt
- templates/
  - index.html
- static/
  - style.css

## Author

Devansh Baghmare
