import tkinter as tk
from tkinter import messagebox

# Create the main application window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x200") # Set window size

# Create a label for instructions
instruction_label = tk.Label(root, text="Enter your password:")
instruction_label.pack(pady=10)

# Create an entry widget for password input
password_entry = tk.Entry(root, show="*", width=30) # show="*" to hide password characters
password_entry.pack(pady=5)
password_entry.bind("<KeyRelease>", lambda event: check_password_strength()) # Check strength on key release

# Create a label to display password strength
strength_label = tk.Label(root, text="Strength: ", font=("Arial", 12, "bold"))
strength_label.pack(pady=10)

def check_password_strength():
    """
    Checks the strength of the entered password based on its length and updates the strength label.
    """
    password = password_entry.get()
    length = len(password)

    if length < 6:
        strength_label.config(text="Strength: Very Weak", fg="red")
    elif 6 <= length < 10:
        strength_label.config(text="Strength: Weak", fg="orange")
    elif 10 <= length < 14:
        strength_label.config(text="Strength: Medium", fg="blue")
    elif 14 <= length < 18:
        strength_label.config(text="Strength: Strong", fg="black")
    else:
        strength_label.config(text="Strength: Very Strong", fg="darkgreen")


# Start the Tkinter event loop
root.mainloop()