# Tests for the worked example. Read these in part 4 of files.md.
from files import add_session, load_sessions, total_hours


def test_total_hours_adds_every_session():
    sessions = [{"topic": "loops", "hours": 2}, {"topic": "files", "hours": 3}]
    assert total_hours(sessions) == 5


def test_missing_file_gives_an_empty_list(tmp_path):
    assert load_sessions(tmp_path / "log.json") == []


def test_sessions_are_still_there_when_we_load_again(tmp_path):
    path = tmp_path / "log.json"
    add_session(path, "loops", 2)
    add_session(path, "files", 3)
    assert load_sessions(path) == [
        {"topic": "loops", "hours": 2},
        {"topic": "files", "hours": 3},
    ]
