# Saves the result of every finished game. You write this in week 1 (see files/files.md).
# Check your work from the python-world folder: python -m pytest game
import json
from pathlib import Path

RESULTS_FILE = Path(__file__).parent / "results.json"


def load_results(path):
    """Return the list of saved results, or an empty list if there is no file yet."""
    raise NotImplementedError


def save_result(path, character, questions_asked):
    """Add one result to the file.

    A result looks like this: {"character": "Omar", "questions_asked": 5}
    """
    raise NotImplementedError


def best_result(results):
    """Return the result with the fewest questions, or None if the list is empty."""
    raise NotImplementedError
