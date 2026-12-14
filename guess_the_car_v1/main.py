"""Simple car silhouette guessing quiz"""

import tkinter as tk  # Creates the interface

from questions import QUESTIONS  # Imports car questions
from display_question import display_question  # Displays questions
from user_answer import submit_answer  # Checks player answers


# Store the current game progress
game_state = {
    "question_index": 0,
    "score": 0,
    "answered": False
}

NUMBER_OF_QUESTIONS = len(QUESTIONS)


# Create the window
window = tk.Tk()
window.title("Guess the Car")
window.geometry("800x600")


def next_question():
    """move to the next question or finish quiz"""

    if not game_state["answered"]:
        return

    game_state["question_index"] += 1

    if game_state["question_index"] < NUMBER_OF_QUESTIONS:
        game_state["answered"] = False

        display_question(
            QUESTIONS[game_state["question_index"]],
            question_label,
            answer_buttons,
            image_label
        )

        feedback_label.config(text="") #clears feedback from previous question 
        next_button.config(state="disabled") # disables next button until question is answered

    else:
        show_results() # if no questions left


def show_results():
    """Display the final score """

    question_label.config(text="Quiz complete!")

    score_label.config(
        text=f"Final score: {game_state['score']} / {NUMBER_OF_QUESTIONS}"
    )

    image_label.config(image="", text="Thanks for playing!")
    #image_label.image = None

    feedback_label.config(text="Quiz finished!")

    for button in answer_buttons:
        button.pack_forget()

    next_button.pack_forget()


# Create the labels
question_label = tk.Label(window, text="")
question_label.pack()

image_label = tk.Label(window)
image_label.pack()

score_label = tk.Label(window, text="Score: 0")
score_label.pack()

feedback_label = tk.Label(window, text="")
feedback_label.pack()


# Create the answer buttons
answer_buttons = []

for index in range(4):

    button = tk.Button(
        window,
        command=lambda i=index: submit_answer(
            i,
            game_state,
            feedback_label,
            score_label,
            answer_buttons,
            next_button
        )
    )

    button.pack()
    answer_buttons.append(button)


# Create the next question button
next_button = tk.Button(
    window,
    text="Next Question",
    command=next_question,
    state="disabled"
)

next_button.pack()


# Display the first question
display_question(
    QUESTIONS[game_state["question_index"]],
    question_label,
    answer_buttons,
    image_label
)

window.mainloop()