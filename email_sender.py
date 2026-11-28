import csv
import smtplib
import time
from email.message import EmailMessage

def load_recipients(filename="recipients.csv"):
    recipients = []
    with open(filename, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            recipients.append(row)
    return recipients

print(load_recipients())