from tkinter import *
from time import strftime
from datetime import datetime

root = Tk()
root.title("Digital Clock")
root.geometry("800x500")
root.config(bg="black")

title = Label(root, text="✨ DIGITAL CLOCK ✨", font=("Arial", 40, "bold"), bg="black", fg="white")
title.pack(pady=20)

frame = Frame(root, bg="black")
frame.pack(pady=20)

clock_label = Label(frame, font=("Arial", 100, "bold"), bg="black", fg="cyan")
clock_label.grid(row=0, column=0, columnspan=3, pady=20)

date_label = Label(frame, font=("Arial", 30), bg="black", fg="lightgreen")
date_label.grid(row=1, column=0, columnspan=3)

day_label = Label(frame, font=("Arial", 25), bg="black", fg="orange")
day_label.grid(row=2, column=0, columnspan=3, pady=10)

info_frame = Frame(root, bg="black")
info_frame.pack(pady=20)

hour_label = Label(info_frame, text="Hours", font=("Arial", 20), bg="black", fg="cyan")
hour_label.grid(row=0, column=0, padx=30)
minute_label = Label(info_frame, text="Minutes", font=("Arial", 20), bg="black", fg="cyan")
minute_label.grid(row=0, column=1, padx=30)
second_label = Label(info_frame, text="Seconds", font=("Arial", 20), bg="black", fg="cyan")
second_label.grid(row=0, column=2, padx=30)

def update_time():
    now = datetime.now()
    time_string = now.strftime("%H:%M:%S %p")
    date_string = now.strftime("%d %B %Y")
    day_string = now.strftime("%A")

    clock_label.config(text=time_string)
    date_label.config(text=date_string)
    day_label.config(text=day_string)

    root.after(1000, update_time)

def exit_app():
    root.destroy()

btn_frame = Frame(root, bg="black")
btn_frame.pack(pady=10)

exit_button = Button(btn_frame, text="Exit", font=("Arial", 20, "bold"), bg="red", fg="white", width=10, command=exit_app)
exit_button.pack()

update_time()
root.mainloop()
