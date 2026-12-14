"""Answer-checking and scoring functions"""


POINTS_PER_CORRECT_ANSWER = 1


def check_answer(selected_answer, correct_answer):
    """Return True for a matching answer and False otherwise"""
    if not isinstance(selected_answer, str) or not isinstance(
        correct_answer, str
    ):
        raise ValueError("Answers must be text.")
    if not selected_answer.strip() or not correct_answer.strip():
        raise ValueError("Answers must not be empty.")
    return selected_answer == correct_answer


def calculate_score(current_score, answer_is_correct):
    """Return the new score; incorrect answers do not lose points."""
    if type(current_score) is not int or current_score < 0:
        raise ValueError("The score must be a non-negative integer.")
    if type(answer_is_correct) is not bool:
        raise ValueError("The answer result must be True or False.")

    if answer_is_correct:
        return current_score + POINTS_PER_CORRECT_ANSWER
    else:
        return current_score
