# logs/log_generator.py

import random

from datetime import datetime

# -----------------------------------
# Dynamic Security Incident Generator
# -----------------------------------

def generate_security_logs():

    current_time = datetime.now()

    security_events = [

        f"{current_time} INFO User login success from 10.0.0.5",

        f"{current_time} WARNING Multiple failed logins from 192.168.1.10",

        f"{current_time} WARNING Possible brute force attack detected",

        f"{current_time} ERROR Unauthorized access attempt",

        f"{current_time} CRITICAL Account locked due to suspicious activity",

        f"{current_time} WARNING Suspicious PowerShell execution detected",

        f"{current_time} ERROR Malware signature detected on endpoint",

        f"{current_time} WARNING Abnormal outbound traffic detected",

        f"{current_time} CRITICAL Privilege escalation attempt detected",

        f"{current_time} WARNING Multiple MFA failures detected"
    ]

    selected_logs = random.sample(
        security_events,
        6
    )

    final_logs = "\n".join(selected_logs)

    with open(
        "logs/security_logs.txt",
        "w"
    ) as file:

        file.write(final_logs)

    return final_logs