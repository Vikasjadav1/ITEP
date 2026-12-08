# 13. Log System

# Using a+:

# Maintain log entries with timestamps.

# Example:

# [10:30] User Login

from datetime import datetime

try:
    with open("13.txt", "a+") as f:
        activity = input("Enter activity: ")
        timestamp = datetime.now().strftime("%H:%M")
        log = f"[{timestamp}] {activity}\n"
        f.write(log)
        print("Log added successfully!")

except OSError as e:
    print("Something went wrong:", e)