# IAM JML Automation

A Python-based Identity and Access Management project that automates Joiner, Mover and Leaver employee access management.

## Project Description

This project simulates how organizations manage employee application access during joining, moving between roles, and leaving the company.

## Features

- Grants access based on employee roles.
- Removes unnecessary permissions.
- Validates manager approvals.
- Rejects invalid access requests.
- Generates current access reports.
- Maintains audit logs with timestamps.

## Technologies Used

- Python
- CSV
- Git
- GitHub

## Project Files

- `roles.csv` – Defines role-based permissions.
- `hr_events.csv` – Contains employee events.
- `jml.py` – Main Python automation program.
- `current_access.csv` – Generated employee access report.
- `audit_log.csv` – Records all access activities.

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

   `python jml.py`

## Expected Output

The application grants and revokes access based on employee roles and generates two reports:

- current_access.csv
- audit_log.csv

All employee information is fictional. This is a learning simulation.