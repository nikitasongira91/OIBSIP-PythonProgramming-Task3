import tkinter as tk
from tkinter import messagebox
import secrets
import string
import pyperclip

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("500x600")
root.configure(bg="#E3F2FD")

heading = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial", 20, "bold"),
    bg="#E3F2FD",
    fg="#0D47A1"
)

heading.pack(pady=20)
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12),
    bg="#E3F2FD"
)
length_label.pack()

length_spinbox = tk.Spinbox(
    root,
    from_=8,
    to=50,
    width=10,
    font=("Arial", 12)
)
length_spinbox.pack(pady=10)
uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Uppercase Letters", variable=uppercase_var, bg="#E3F2FD").pack(anchor="w", padx=100)
tk.Checkbutton(root, text="Lowercase Letters", variable=lowercase_var, bg="#E3F2FD").pack(anchor="w", padx=100)
tk.Checkbutton(root, text="Numbers", variable=numbers_var, bg="#E3F2FD").pack(anchor="w", padx=100)
tk.Checkbutton(root, text="Symbols", variable=symbols_var, bg="#E3F2FD").pack(anchor="w", padx=100)
exclude_var = tk.BooleanVar()

tk.Checkbutton(
    root,
    text="Exclude Ambiguous (0 O l 1)",
    variable=exclude_var,
    bg="#E3F2FD"
).pack(anchor="w", padx=100)
password_label = tk.Label(
    root,
    text="Generated Password",
    font=("Arial", 12, "bold"),
    bg="#E3F2FD"
)
password_label.pack(pady=(20,5))

password_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12),
    justify="center"
)
password_entry.pack(pady=5)

def generate_password():
    characters = ""

    if uppercase_var.get():
        characters += string.ascii_uppercase

    if lowercase_var.get():
        characters += string.ascii_lowercase

    if numbers_var.get():
        characters += string.digits

    if symbols_var.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showerror("Error", "Please select at least one character type.")
        return

    length = int(length_spinbox.get())

    if exclude_var.get():
        for ch in "0O1l":
            characters = characters.replace(ch, "")

    password = "".join(secrets.choice(characters) for _ in range(length))
   
   
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    password_history.insert(0, password)

    if len(password_history) > 5:
        password_history.pop()

    history_listbox.delete(0, tk.END)

    for item in password_history:
        history_listbox.insert(tk.END, item)
    selected = sum([
        uppercase_var.get(),
        lowercase_var.get(),
        numbers_var.get(),
        symbols_var.get()
    ])

    if length >= 12 and selected >= 3:
        strength_label.config(text="Strength: Strong 💪", fg="green")
    elif length >= 8 and selected >= 2:
        strength_label.config(text="Strength: Medium 🙂", fg="orange")
    else:
        strength_label.config(text="Strength: Weak 😟", fg="red")
def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Generate a password first.")
    else:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
generate_button = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white"
)
generate_button.pack(pady=15)
strength_label = tk.Label(
    root,
    text="Strength: ",
    font=("Arial", 12, "bold"),
    bg="#E3F2FD",
    fg="blue"
)
strength_label.pack(pady=5)
copy_button = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#2196F3",
    fg="white",
    command=lambda: copy_password()
)

copy_button.pack(pady=10)
history_label = tk.Label(
    root,
    text="Last 5 Passwords",
    font=("Arial", 12, "bold"),
    bg="#E3F2FD"
)
history_label.pack(pady=(15,5))

history_listbox = tk.Listbox(
    root,
    width=40,
    height=5,
    font=("Arial", 11)
)
history_listbox.pack()

password_history = []
footer = tk.Label(
    root,
    text="Developed by Nikita Songira\nPython Internship - Oasis Infobyte",
    font=("Arial", 9),
    bg="#E3F2FD",
    fg="gray"
)
footer.pack(side="bottom", pady=10)
root.mainloop()