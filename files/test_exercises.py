# These tests check your answers in exercises.py. You don't need to change them.
from exercises import add_note, count_lines, load_settings


def test_count_lines(tmp_path):
    path = tmp_path / "names.txt"
    path.write_text("Adam\nBella\nOmar\n", encoding="utf-8")
    assert count_lines(path) == 3


def test_count_lines_in_an_empty_file(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")
    assert count_lines(path) == 0


def test_add_note_keeps_the_old_notes(tmp_path):
    path = tmp_path / "notes.txt"
    add_note(path, "learn files")
    add_note(path, "learn tests")
    assert path.read_text(encoding="utf-8") == "learn files\nlearn tests\n"


def test_load_settings(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text('{"sound": true, "level": 2}', encoding="utf-8")
    assert load_settings(path) == {"sound": True, "level": 2}


def test_load_settings_when_the_file_is_missing(tmp_path):
    assert load_settings(tmp_path / "settings.json") == {}


def test_load_settings_when_the_file_is_broken(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text('{"sound": tru', encoding="utf-8")
    assert load_settings(path) == {}
