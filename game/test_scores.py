# These tests check your work in scores.py and game.py. You don't need to change them.
import game
import scores


def test_no_file_means_no_results(tmp_path):
    assert scores.load_results(tmp_path / "results.json") == []


def test_every_result_is_kept(tmp_path):
    path = tmp_path / "results.json"
    scores.save_result(path, "Omar", 5)
    scores.save_result(path, "Bella", 4)
    assert scores.load_results(path) == [
        {"character": "Omar", "questions_asked": 5},
        {"character": "Bella", "questions_asked": 4},
    ]


def test_best_result_has_the_fewest_questions():
    results = [
        {"character": "Omar", "questions_asked": 5},
        {"character": "Bella", "questions_asked": 4},
        {"character": "Tom", "questions_asked": 6},
    ]
    assert scores.best_result(results) == {"character": "Bella", "questions_asked": 4}


def test_best_result_of_an_empty_list():
    assert scores.best_result([]) is None


def test_the_game_saves_a_result(tmp_path, monkeypatch):
    # Use a temporary file, so the test never touches your real results.
    path = tmp_path / "results.json"
    monkeypatch.setattr(scores, "RESULTS_FILE", path)
    monkeypatch.setattr(game, "RESULTS_FILE", path, raising=False)

    browser = game.app.test_client()
    response = browser.post("/result", json={"character": "Omar", "questions_asked": 5})

    assert response.status_code == 200
    assert response.get_json() == {"best": {"character": "Omar", "questions_asked": 5}}
    assert scores.load_results(path) == [{"character": "Omar", "questions_asked": 5}]
