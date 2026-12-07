import tkinter as tk

def display_car_image(image_label,image_filename):
    """Displays the car image"""
    car_image = tk.PhotoImage(file=f"images/{image_filename}")

    #smaller image size
    car_image = car_image.subsample(4, 4)  

    image_label.config(image=car_image)
    image_label.image = car_image