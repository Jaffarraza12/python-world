# Week 1: Teaching plan

> A 2-hour class on files and tests

Finish [files.md](files.md) yourself before you teach this. The class covers the same four parts, but the learners don't need your game or this repository.

**Learners should already know:** variables, lists, dictionaries, loops, functions and `try` / `except`.

This is not a first Python class. If your learners are new to those topics, teach them first with the notes already in this repository, and come back to this class later.

**They need:** Python, a code editor, and pytest (`pip install pytest`). Ask them to install these before the class.

## Plan

| Minutes | What you do |
|---|---|
| 0–10 | **Start with the problem.** Play your game, restart it, and show that the best score is still there. Ask: "Where was that number while the program was stopped?" |
| 10–30 | **Part 1: text files.** Type the code live. Run it twice with `"w"`, then twice with `"a"`. Ask for a guess before each run. |
| 30–50 | **Part 2: JSON.** Save a dictionary, then open the file in the editor so everyone sees the text. |
| 50–60 | Break |
| 60–75 | **Part 3: missing files.** Delete the file, run the program and read the error together. Then add `try` / `except`. |
| 75–90 | **Part 4: tests.** Write one test that passes. Break the code on purpose and read the failure together. |
| 90–115 | **Class exercise** (below). Walk around and help. |
| 115–120 | **Finish.** Ask the four questions below. |

If you are running late, shorten part 4 and keep the exercise. Learners remember what they type themselves.

## Class exercise: a shopping list that remembers

Give the learners this task:

> Write `shopping.py`. Each time it runs, it asks for one item, adds it to the list in `shopping.json`, and prints the whole list. It must also work the first time, when there is no file.

<details>
<summary>One possible answer</summary>

```python
import json

def load_items():
    try:
        with open("shopping.json", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

items = load_items()
items.append(input("Item: "))

with open("shopping.json", "w", encoding="utf-8") as file:
    json.dump(items, file, indent=2)

for item in items:
    print("-", item)
```

</details>

**For those who finish early:** don't add an item that is already in the list.

## Mistakes you will see

| What the learner sees | Why | What to ask them |
|---|---|---|
| Only the last item is saved | They write a new list and never load the old one | "What was in the file before you opened it with `w`?" |
| `JSONDecodeError: Extra data` | They used mode `"a"` with JSON | "Open the file. Is that one list or two?" |
| `JSONDecodeError: Expecting value` | The file is empty, often because the program stopped halfway | "What is inside the file right now?" |
| `FileNotFoundError`, but they can see the file | The program runs from a different folder | "Which folder is your terminal in?" |
| All items on one line | They forgot `\n` in `write()` | "Who ends the line: you or Python?" |

## Questions for the end, with answers

1. **What does mode `"w"` do to a file that already has content?** It deletes the old content as soon as the file is opened.
2. **Why can't you append to a JSON list with mode `"a"`?** The file would hold two lists side by side, `[...][...]`, and that is not valid JSON.
3. **Why is `except FileNotFoundError:` better than `except:`?** It catches only the problem you expect. A plain `except:` also hides real mistakes.
4. **Why do tests use `tmp_path`?** The test gets its own empty folder, so it never changes your real files and gives the same result every time.
