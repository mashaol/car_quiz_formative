from questions import QUESTIONS # import car questions
from quiz_logic import check_answer # import answer checking

def submit_answer(option_index, game_state, feedback_label,
                  score_label, answer_buttons, next_button):
    """Check the player's answer and update the score"""

    # Stop if the player has already answered to prevent double scoring
    if game_state["answered"]:
        return

    # Get the current question and selected answer using question index and option index
    question = QUESTIONS[game_state["question_index"]]
    selected_answer = question["options"][option_index]

    # Check whether the answer is correct
    correct = check_answer(selected_answer, question["correct_answer"])

    # Update game state that question is answered
    game_state["answered"] = True

    # Update score and display feedback
    if correct:
        game_state["score"] += 1
        feedback_label.config(text="Correct!")
    else:
        feedback_label.config(text="Incorrect!")

    # Display new score
    score_label.config(text=f"Score: {game_state['score']}")

    # Disable the answer buttons
    for button in answer_buttons:
        button.config(state="disabled")

    # Next question button
    next_button.config(state="normal")