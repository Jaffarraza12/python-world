# Week 1: Files and tests

> Make your program remember things after it stops

By the end of this week, your guessing game will save every result to a file and show the best score.

| Time | What you do |
|---|---|
| **Learn, 3 hours** | Parts 1 to 4 (80 minutes), exercises (40 minutes), then the game (1 hour) |
| **Teach, 2 hours** | Teach parts 1 to 4 to your class with [teach.md](teach.md) |

## Setup

Run these from the `python-world` folder. Every command in this lesson runs from there.

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
pip install flask pytest
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install flask pytest
```

## If you know PHP and Laravel

You have done all of this before. Only the names are new:

| PHP / Laravel | Python |
|---|---|
| `file_get_contents($path)` | `open(path)` and then `file.read()` |
| `file_put_contents($path, $text)` | `open(path, "w")` and then `file.write(text)` |
| `file_put_contents($path, $text, FILE_APPEND)` | `open(path, "a")` and then `file.write(text)` |
| `json_encode($data)` / `json_decode($text, true)` | `json.dumps(data)` / `json.loads(text)` |
| `try { } catch (Exception $e) { }` | `try:` / `except Exception as e:` |
| `$this->assertSame(5, $total)` in PHPUnit | `assert total == 5` in pytest |
| `Route::post('/result', ...)` | `@app.route("/result", methods=["POST"])` |
| `composer require` and `vendor/` | `pip install` and `.venv/` |

One difference to watch: PHP gives you a warning and `false` when a file is missing. Python stops with an error, so you must catch it.

---

# Lesson

## Part 1: Read and write text files

A variable lives in memory, so it disappears when the program stops. A file stays on the disk.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learn files\n")

with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())   # Learn files
```

- **`with`** closes the file for you, even if an error happens inside the block.
- **`encoding="utf-8"`** makes Urdu, Arabic and emoji work the same on every computer.
- **`\n`** ends the line. `write()` does not add it for you.
- **`strip()`** removes the `\n` when you read the line back.

The second argument of `open()` is the **mode**:

| Mode | Meaning | If the file already exists |
|---|---|---|
| `"r"` | Read (the default) | Opens it |
| `"w"` | Write | **Deletes the old content first** |
| `"a"` | Append | Adds to the end |

**Try it:** run the code above twice. How many lines are in `notes.txt`? Change `"w"` to `"a"` and run it twice more. How many lines are there now, and why?

## Part 2: Save lists and dictionaries with JSON

A text file holds only text, but your programs use lists and dictionaries. **JSON** is a text format that can store both. It is also what web APIs send, and your game already uses it in the `/answer` route.

```python
import json

player = {"name": "Sara", "wins": 3}

with open("player.json", "w", encoding="utf-8") as file:
    json.dump(player, file, indent=2)

with open("player.json", encoding="utf-8") as file:
    loaded = json.load(file)

print(loaded["wins"] + 1)   # 4
```

- **`json.dump(data, file)`** writes Python data to a file.
- **`json.load(file)`** reads it back as Python data. `wins` is still a number, so you can add to it.

You can't add to a JSON list with mode `"a"`, because the file would become `[...][...]`, which is not valid JSON. Use three steps instead: **read it all, change it in memory, write it all back.**

**Try it:** open `player.json` in your editor and delete the last `}`. Run only the part that loads the file. What is the name of the error?

**Practise more:** [json_practice.py](json_practice.py) loads [students.json](students.json), adds and appends data, and saves it again. It ends with four small tasks for you.

```bash
python files/json_practice.py
```

## Part 3: When the file is not there

The first time your program runs, there is no file to read, so `open()` raises `FileNotFoundError`. You already know `try` and `except`:

```python
import json

def load_sessions(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
```

Catch only the error you expect. A plain `except:` would also hide your typing mistakes, and you would see an empty list with no idea why.

**Try it:** read [files.py](files.py), which puts parts 1 to 3 together. Guess what it prints the first time and the second time. Then check:

```bash
python files/files.py
python files/files.py
```

## Part 4: Test your code

So far you have checked your code by running it and looking at the output. A **test** does that checking for you, every time, in a second.

```python
def test_total_hours_adds_every_session():
    sessions = [{"topic": "loops", "hours": 2}, {"topic": "files", "hours": 3}]
    assert total_hours(sessions) == 5
```

- **`assert`** means "this must be true". If it isn't, the test fails.
- **pytest** finds files named `test_*.py` and runs every function whose name starts with `test_`.
- **`tmp_path`** is an empty temporary folder that pytest gives your test, so it never touches your real files.

```bash
python -m pytest files/test_files.py
```

You should see `3 passed`.

**Try it:** in `files.py`, change `total += session["hours"]` to `total = session["hours"]`. Run the tests and read the failure. Which number did it get, and which did it expect? Then change it back.

---

# Practice

## Exercises (40 minutes)

Open [exercises.py](exercises.py) and write the three functions. Check your answers:

```bash
python -m pytest files/test_exercises.py
```

All 6 tests fail at the start. You are finished when you see `6 passed`. Do one function at a time, and read the last lines of the output first.

<details>
<summary>Hints, if you are stuck for more than 10 minutes</summary>

1. `count_lines`: start a counter at 0 and loop over the file.
2. `add_note`: which mode keeps the old content? Remember the `\n`.
3. `load_settings`: you can write two `except` blocks. The second error is `json.JSONDecodeError`.

</details>

## Add it to your game (1 hour)

The web page is ready: when a game ends, it sends the result to `/result`. Python does not have that route yet, so the page says "This result was not saved." You will fix that.

**Step 1.** Write the three functions in [game/scores.py](../game/scores.py). They are close to the ones in `files.py`, but try without copying.

**Step 2.** In [game/game.py](../game/game.py), add `import scores` under the Flask import. Then add a `/result` route above `if __name__ == "__main__":`. Your `/answer` route is a good model. The new route should:

1. Read the data that the page sent: `{"character": "Omar", "questions_asked": 5}`
2. Save it with `scores.save_result`, using `scores.RESULTS_FILE` as the path
3. Load all the results and find the best one
4. Return it with `jsonify(best=...)`

**Step 3.** Run the tests until you see `5 passed`:

```bash
python -m pytest game
```

**Step 4.** Play a real game:

```bash
python game/game.py
```

Open http://localhost:5001 and finish a game. Stop the program, start it again and play once more. If the best score from before is still there, your game remembers.

**Extra challenge:** what happens if someone sends a character that doesn't exist, such as `"Batman"`? Make the route return an error with status 400, and write your own test for it.

## Check yourself

Answer these out loud without looking back. If you can explain them in your own words, you are ready to teach them. The answers are in [teach.md](teach.md).

1. What does mode `"w"` do to a file that already has content?
2. Why can't you append to a JSON list with mode `"a"`?
3. Why is `except FileNotFoundError:` better than `except:`?
4. Why do the tests use `tmp_path` and not your real `results.json`?
