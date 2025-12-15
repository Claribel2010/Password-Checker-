import random
import string 
import tkinter as tk
from tkinter import ttk


def generate_suggestion(password):
    special_characters= "!@#$%^&*()_-+={}[]|\:;<>,.?/"
    suggestion =password
    if not any(char.isupper() for char in suggestion):
        suggestion+=random.choice(string.ascii_uppercase)
    if not any(char.islower() for char in suggestion):
        suggestion+=random.choice(string.ascii_lowercase)
    if not any(char.isdigit() for char in suggestion):
        suggestion+=random.choice(string.digits)
    if not any(char in special_characters for char in suggestion):
        suggestion+=random.choice(special_characters)

    while len(suggestion) <8:
        suggestion += random.choice(string.ascii_letters+string.digits)

    return suggestion


def get_password_feedback(password):
    length=len(password) >=8
    has_upper= any(char.isupper() for char in password)
    has_lower =any(char.islower() for char in password)
    has_digit= any(char.isdigit() for char in password)
    special_characters= "!@#$%^&*()_-+={}[]|\:;<>,.?/"
    has_special= any(char in special_characters for char in password)

    score=0
    if length:
        score +=1
    if has_upper:
        score+=1
    if has_lower:
        score+=1
    if has_digit:
        score+=1
    if has_special:
        score+=1


    if score==5:
        rating="Very Strong"
        color="green"
    elif score==4:
        rating="Strong"
        color="orange"
    elif score==2 or score==3:
        rating="Weak"
        color="red"
    else:
        rating="Very Weak"
        color="red"

    feedback=f"Password Strength:{rating}\nScore: {score}/5\n\nFeedback:\n"
    if not length:
        feedback+="Use at least 8 characters\n"
    if not has_upper:
        feedback+="Add at least one uppercase letter(A-Z)\n"

    if not has_lower:
        feedback+="Add at least one lowercase letter(a-z)\n"
    if not has_digit:
        feedback+="Include at least one digit(0-9)\n"
    if not has_special:
        feedback+="Add at least one special character(!@# etc.)\n "

    if score==5:
        feedback+=f"\nGreat job! Your password meets all security requirements"
    else:
        suggestion = generate_suggestion(password)
        feedback+=f"\nSuggested password:\n{suggestion}"

    return feedback,color,score


def check_password_gui():
    password = password_entry.get()
    feedback,color, score=get_password_feedback(password)
    feedback_label.config(text=feedback, foreground=color)

    if score<5:
        try_again_button.pack(pady=10)
    else: 
        try_again_button.pack_forget()


def clear_fields():
    password_entry.delete(0,tk.END)
    feedback_label.config(text="")
    try_again_button.pack_forget()
    password_entry.focus()





root=tk.Tk()
root.title("Password Strength Checker")
root.geometry("600x500")
root.resizable(False, False)
root.configure(bg="#d1dae7")

style= ttk.Style()
style.configure("TButton",font=("Arial", 12), padding=6)
style.configure("TLabel", font=("Arial", 11))

title_label =ttk.Label(root, text ="Password Strength Checker", font=("Arial",16,"bold"))
title_label.pack(pady=10)

password_entry = ttk.Entry(root, width=40)
password_entry.pack(pady=10)
password_entry.focus()

check_button = ttk.Button(root, text="Check Password", command=check_password_gui)
check_button.pack(pady=10)

try_again_button=ttk.Button(root,text="Try Again", command=clear_fields)
try_again_button.pack_forget()

feedback_label = tk.Label(root, text="", justify="left",bg="#f0f2f5", font =("Arial",11))
feedback_label.pack(padx=20, pady=10, fill="both", expand=True)
root.mainloop()
                       
