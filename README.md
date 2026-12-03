File Integrity Monitoring System

Project Overview

The File Integrity Monitoring System is a Python-based cybersecurity project designed to monitor files and detect unauthorized changes using SHA-256 hashing.

It helps identify file creation, modification, and deletion and generates security alerts.

Features

- SHA-256 file hashing
- File creation detection
- File modification detection
- File deletion detection
- Baseline management
- Security event logging
- Text-based security reports
- Email notifications for security alerts

Technologies Used

- Python
- SHA-256 Hashing
- JSON
- Logging
- SMTP Email
- Visual Studio Code

Project Structure

File-Integrity-Monitoring-System/
│
├── main.py
├── .gitignore
├── security_report.txt
└── README.md
|__sample_files
|__requriments.txt 

Installation

1. Clone the repository:

git clone https://github.com/123k890/File-Integrity-Monitoring-System.git

2. Open the project folder.

3. Install the required package:

pip install -r requirements.txt

4. Configure your email credentials using a local ".env" file. Never upload this file to GitHub.

5. Run the project:

python main.py

How It Works

1. The system calculates SHA-256 hashes of monitored files.
2. It compares current hashes with the saved baseline.
3. It detects newly created, modified, and deleted files.
4. It records security events in log files.
5. It generates security reports and sends email alerts.

Learning Outcomes

- Understanding file integrity monitoring
- Practical implementation of SHA-256 hashing
- Python automation
- Security event logging
- Email alert integration

Author

Khushi Verma

Cybersecurity Project | Python
