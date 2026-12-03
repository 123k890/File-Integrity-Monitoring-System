from dotenv import load_dotenv
import hashlib
import time
import json
import logging
import smtplib
import os
from email.message import EmailMessage
from pathlib import Path

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

print("Email configured:",
      bool(EMAIL_ADDRESS))
print("Password configured:",
      bool(EMAIL_PASSWORD))

logging.basicConfig(
    filename="file_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

folder = Path("sample_files")

print("=" * 45)
print("     FILE INTEGRITY MONITORING SYSTEM")
print("=" * 45)

def send_email_alert(subject, body):

    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        print("Email credentials not configured!")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = EMAIL_ADDRESS
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:

            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

            server.send_message(msg)

            print("Step 5: Email sent successful!")

    except Exception as e:
        print("Email sending failed:", type(e).__name__, e)

def calculate_hash(path):
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        for data in iter(lambda: file.read(4096), b""):
            sha256.update(data)

    return sha256.hexdigest()

from datetime import datetime

def log_event(event, file_name):
    with open("logs.txt", "a") as log_file:
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_file.write(f"[{time_now}] {event}: {file_name}\n")

def generate_report(created, modified, deleted, total):
    with open("security_report.txt", "w") as report:
        report.write("FILE INTEGRITY MONITORING REPORT\n")
        report.write("=" * 40 + "\n")
        report.write(f"Report Generated: {datetime.now()}\n")
        report.write(f"Files Currently Monitored: {total}\n")
        report.write(f"Total Files Created: {created}\n")
        report.write(f"Total Files Modified: {modified}\n")
        report.write(f"Total Files Deleted: {deleted}\n")
        report.write("=" * 40 + "\n")          

def get_files():
    return {
        file.name: calculate_hash(file)
        for file in folder.iterdir()
        if file.is_file()
    }

def save_baseline(files):
    with open("baseline.json", "w") as baseline_file:
        json.dump(files, baseline_file, indent=4)

        print("Baseline saved Successfully!")

def load_baseline():
    try:
        with open("baseline.json", "r")as baseline_file:
         return json.load(baseline_file)

    except FileNotFoundError:
        print("Baseline file not found!")
        return{}

def create_baseline():
    files = get_files()
    save_baseline(files)
    print("Baseline created successfully!")

def compare_baseline():
    old_files = load_baseline()
    current_files = get_files()

    if old_files == current_files:
        print("No changes detected, System is secure.")

    else: 
        print("WARNING! File changes detected.")                

if not folder.exists():
    print("Folder not found!")

else:
    previous_files = get_files()

    if Path("baseline.json").exists():
        trusted_baseline = load_baseline()
        print("Existing trusted baseline loaded!")

    else:
        trusted_baseline = previous_files.copy() 
        save_baseline(trusted_baseline)    

    created_count = 0
    modified_count = 0
    deleted_count = 0

    print("\nMonitoring folder:", folder)
    print("Existing files:", list(previous_files.keys()))
    print("\nMonitoring started...")
    log_event("MONITORING STARTED", str(folder))

    baseline_warning_shown = False

    try:
        while True:
            time.sleep(2)

            current_files = get_files()

            created_before = created_count
            modified_before = modified_count
            deleted_before = deleted_count

            trusted_baseline = load_baseline()

            if trusted_baseline != current_files:
                if not baseline_warning_shown:
                    print("\n[SECURITY WARNING] Baseline mismatch detected!")
                    baseline_warning_shown = True

            else:
                baseline_warning_shown = False        

            # Detect new files
            for name in current_files:
                if name not in previous_files:
                    print("\nALERT: NEW FILE CREATED!")
                    print("File Name:", name)
                    log_event("CREATED", name)
                    created_count += 1
                    logging.info(f"New File created:{name}")
                    send_email_alert("New File Created - FIMS", f"Anew file has been created:{name}")


            # Detect deleted files
            for name in previous_files:
                if name not in current_files:
                    print("\nALERT: FILE DELETED!")
                    print("File Name:", name)
                    print("[SECURITY WARNING] A monitored file has been deleted!")
                    log_event("DELETED", name)
                    deleted_count += 1
                    logging.warning(f"File deleted:{name}")
                    send_email_alert("File Deleted - FIMS",f"Warning! A monitored file has been deleted: {name}")

            # Detect modified files
            for name in current_files:
                if name in previous_files:
                    if current_files[name] != previous_files[name]:
                        print("\nALERT: FILE MODIFIED!")
                        print("File Name:", name)
                        print("[SECURITY WARNING] File integrity compromised!")
                        log_event("MODIFIED", name)
                        modified_count += 1
                        logging.warning(f"File modified:{name}")
                        send_email_alert("File Modified - FIMS", f"Warning! File Integrity compromised: {name}")

            if ( created_count != created_before
                or modified_count != modified_before
                or deleted_count != deleted_before
            ):
                
                print("\n" + "=" * 40)
                print("        SECURITY DASHBOARD")
                print("=" * 40)

                print("Files Currently Monitored:", len(current_files))
                print("Total Files Created:", created_count)
                print("Total Files Modified:", modified_count)
                print("Total Files Deleted:", deleted_count)

                print("=" *40)

            generate_report(created_count, modified_count, deleted_count, len(current_files))

            previous_files = current_files

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
        log_event("MONITORING STOPPED", str(folder))