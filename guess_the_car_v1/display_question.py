"""Display the car image and multiple-choice answers in the quiz"""

from display_image import display_car_image


def display_question(question, question_label, answer_buttons, image_label):
    """Display the car image and multiple-choice answers."""

    question_label.config(text="Which car is this?")

    display_car_image(image_label, question["image"])
    for index in range(4):
        answer_buttons[index].config(
            text=question["options"][index],
            state = "normal"
        )