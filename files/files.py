# Worked example: a study log that remembers your hours after the program stops.
# Run it twice from the python-world folder: python files/files.py
import json
from pathlib import Path

LOG_FILE = Path(__file__).parent / "study_log.json"


def load_sessions(path):
    """Return the saved sessions, or an empty list if nothing is saved yet."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def add_session(path, topic, hours):
    """Add one study session to the file."""
    sessions = load_sessions(path)                        # 1. read what is there
    sessions.append({"topic": topic, "hours": hours})     # 2. change it in memory
    with open(path, "w", encoding="utf-8") as file:       # 3. write it all back
        json.dump(sessions, file, indent=2)


def total_hours(sessions):
    """Add up the hours of every session."""
    total = 0
    for session in sessions:
        total += session["hours"]
    return total


if __name__ == "__main__":
    add_session(LOG_FILE, "files", 2)
    sessions = load_sessions(LOG_FILE)
    print("Sessions saved:", len(sessions))
    print("Total hours:", total_hours(sessions))
