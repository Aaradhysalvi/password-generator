
import tkinter as tk
from tkinter import messagebox
import string
import secrets


# Main application window
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("500x550")
root.resizable(False, False)
root.configure(bg="#101827")


# Heading
title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    fg="#38BDF8",
    bg="#101827"
)
title.pack(pady=25)


# Description
subtitle = tk.Label(
    root,
    text="Create strong and secure passwords",
    font=("Arial", 11),
    fg="white",
    bg="#101827"
)
subtitle.pack()


# Password length
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12, "bold"),
    fg="white",
    bg="#101827"
)
length_label.pack(pady=(25, 5))

length_value = tk.IntVar(value=16)

length_slider = tk.Scale(
    root,
    from_=8,
    to=64,
    orient="horizontal",
    variable=length_value,
    length=300,
    bg="#101827",
    fg="white",
    highlightthickness=0
)
length_slider.pack()


# Character options
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)


def create_checkbox(text, variable):
    checkbox = tk.Checkbutton(
        root,
        text=text,
        variable=variable,
        font=("Arial", 11),
        fg="white",
        bg="#101827",
        selectcolor="#1E293B",
        activebackground="#101827",
        activeforeground="white"
    )
    checkbox.pack(anchor="w", padx=110)


create_checkbox("Uppercase Letters (A-Z)", upper_var)
create_checkbox("Lowercase Letters (a-z)", lower_var)
create_checkbox("Numbers (0-9)", number_var)
create_checkbox("Special Characters (!@#$)", symbol_var)


# Password output
password_entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center",
    width=32,
    bg="#1E293B",
    fg="#38BDF8",
    insertbackground="white",
    relief="flat"
)
password_entry.pack(pady=25, ipady=10)


# Generate password function
def generate_password():

    characters = ""
    selected_groups = []

    if upper_var.get():
        selected_groups.append(string.ascii_uppercase)

    if lower_var.get():
        selected_groups.append(string.ascii_lowercase)

    if number_var.get():
        selected_groups.append(string.digits)

    if symbol_var.get():
        selected_groups.append("!@#$%^&*()-_=+[]{}?")

    if not selected_groups:
        messagebox.showwarning(
            "Warning",
            "Please select at least one character type."
        )
        return

    password_length = length_value.get()

    if password_length < len(selected_groups):
        messagebox.showwarning(
            "Warning",
            "Password length is too short for selected options."
        )
        return

    for group in selected_groups:
        characters += group

    password = [
        secrets.choice(group)
        for group in selected_groups
    ]

    remaining = password_length - len(password)

    password += [
        secrets.choice(characters)
        for _ in range(remaining)
    ]

    secrets.SystemRandom().shuffle(password)

    final_password = "".join(password)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, final_password)


# Copy password function
def copy_password():

    password = password_entry.get()

    if not password:
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo(
        "Success",
        "Password copied to clipboard!"
    )


# Buttons
generate_button = tk.Button(
    root,
    text="GENERATE PASSWORD",
    command=generate_password,
    font=("Arial", 11, "bold"),
    bg="#0284C7",
    fg="white",
    activebackground="#0369A1",
    relief="flat",
    width=25,
    pady=10
)
generate_button.pack(pady=5)


copy_button = tk.Button(
    root,
    text="COPY PASSWORD",
    command=copy_password,
    font=("Arial", 11, "bold"),
    bg="#16A34A",
    fg="white",
    activebackground="#15803D",
    relief="flat",
    width=25,
    pady=10
)
copy_button.pack(pady=10)


# Start application
root.mainloop()
