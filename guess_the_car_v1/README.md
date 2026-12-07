# Guess the Car

## Overview

A simple five-question Python car quiz. Identify each car from four answers,
read the feedback, and see your final score. The game uses functions and
procedures, with no custom classes or third-party libraries.

This version deliberately uses default Tkinter buttons and a plain layout.
The interface is created once at the bottom of `main.py`, and small
procedures update it. There is no custom drawing. A small loop shrinks large
images to fit the display area.

## Install and run

Use Python 3.10 or newer with Tkinter installed. On Windows, enable Tcl/Tk
support in the Python installer. No pip packages are needed.

Open a terminal in this folder and run:

```powershell
python main.py
```

The standard-library `os.path` helpers find `images` beside the game file.
The images therefore load even when the terminal is in a different folder.
The program does not need `pathlib` or any additional packages.

On Windows, `py main.py` is another option. To check that Tkinter is available,
run `python -m tkinter`. A graphical desktop is required.

## How to play

1. Choose one of the four answers.
2. Read the correct/incorrect feedback and revealed answer.
3. Press Next question.
4. After question five, press Show final score.
5. Press Restart to play again with a score of zero.

Each correct answer earns one point. Incorrect answers do not lose points.
Questions appear in a fixed order. There are no timers or extra features.

## Project structure

| File or folder | Responsibility |
| --- | --- |
| `main.py` | Creates the interface and handles gameplay |
| `questions.py` | Stores the five question dictionaries |
| `quiz_logic.py` | Checks answers and calculates scores |
| `images/` | Stores your local PNG silhouettes |

## Add car images

Create an `images` folder beside the Python files. Use your own artwork or
images you have permission to use, with no badges or model names.

| Car | Filename |
| --- | --- |
| Lada Riva | `lada.png` |
| BMW M2 | `m2.png` |
| Porsche 911 | `911.png` |
| Nissan 350Z | `nissan_350z.png` |
| GAZ-21 Volga | `volga.png` |

Prefer white outlines on transparent backgrounds. The image area is dark
so white silhouettes are easy to see.
Black outlines need a light background inside the PNG to remain visible.
Large PNGs are reduced to fit the 600 x 200 image area without stretching.
Tkinter uses whole-number reduction factors, so an image may be smaller
than the available area. Small images are not enlarged.

Missing images show text labelled PLACEHOLDER, not a pretend car silhouette.
Real images are needed for a
meaningful guessing challenge. Missing or unreadable images show explanatory
placeholder text; the detailed error is printed in the terminal. Restart
the application after replacing images.

## Functions and procedures

| Name | What it does |
| --- | --- |
| `display_question()` | Updates the current question and choices |
| `display_car_image(image_filename)` | Loads a PNG or shows placeholder text |
| `submit_answer(option_index)` | Checks and scores one button selection |
| `next_question()` | Advances after an answer or finishes the game |
| `show_results()` | Displays the final score and Restart button |
| `restart_quiz()` | Resets the game and displays question one |
| `check_answer(selected_answer, correct_answer)` | Returns True or False |
| `calculate_score(current_score, answer_is_correct)` | Returns a score |

A function returns useful information. A procedure performs a task and
implicitly returns None. Both use `def` in Python.

The startup block under `if __name__ == "__main__":` creates the labels and
buttons, shows question one, and starts Tkinter's event loop. It runs when
you launch the file, but not when you import it.

For example, `calculate_score(2, True)` returns `3`. The names in its
definition are parameters; `2` and `True` are arguments.

## Programming concepts

- Variables store temporary values such as `selected_answer`.
- `QUESTIONS` is a list of dictionaries; `options` is a list of strings.
- The `game_state` dictionary stores the score and current question.
- Named variables such as `score_label` refer to the widgets being updated.
- `if`/`else` handles answers and the end of the quiz.
- `for` loops create and update the four buttons without repeated code.
- A short `while` loop finds a reduction factor that fits each image.
- UPPERCASE constants store shared dimensions, fonts, and spacing.
- Docstrings explain each function; short import comments explain modules.
- `try`/`except` handles invalid values and unreadable image files.
- Tkinter's event loop handles gameplay without a blocking input loop.

The button callback uses a small `lambda`: it calls `submit_answer()` later,
remembering that button's option index. No custom classes are used.

## Check your work

From a Python shell in this folder:

```python
from quiz_logic import check_answer, calculate_score

assert check_answer("Lada Riva", "Lada Riva") is True
assert check_answer("MINI Cooper", "Lada Riva") is False
assert calculate_score(2, True) == 3
assert calculate_score(2, False) == 2
```

Also check manually that answering twice does not add points, Next does not
skip an unanswered question, missing images are labelled, and Restart resets
the score. Try `calculate_score(-1, True)` to see an explicit validation error.

## Small practice exercises

1. Change the window title or title font.
2. Replace one placeholder with your own outline.
3. Change an incorrect answer option in `questions.py`.
4. Predict the return values of the logic functions before running them.

Follow your university's rules on acknowledging AI assistance.
