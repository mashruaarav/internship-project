import tkinter as tk
from tkinter import ttk, messagebox
import string
import random

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        
        # Apply a simple theme
        style = ttk.Style()
        style.theme_use('clam')
        
        # Define colors and fonts
        bg_color = "#f4f4f9"
        btn_color = "#4CAF50"
        text_color = "#333333"
        font_main = ("Helvetica", 12)
        font_title = ("Helvetica", 16, "bold")
        
        self.root.configure(bg=bg_color)
        
        # Title Label
        title_lbl = tk.Label(self.root, text="Password Generator", font=font_title, bg=bg_color, fg=text_color)
        title_lbl.pack(pady=20)
        
        # Length Frame
        length_frame = tk.Frame(self.root, bg=bg_color)
        length_frame.pack(pady=10)
        
        length_lbl = tk.Label(length_frame, text="Password Length:", font=font_main, bg=bg_color, fg=text_color)
        length_lbl.grid(row=0, column=0, padx=5)
        
        # Spinbox for password length
        self.length_var = tk.IntVar(value=12)
        self.length_spinbox = ttk.Spinbox(length_frame, from_=4, to_=128, textvariable=self.length_var, width=5, font=font_main)
        self.length_spinbox.grid(row=0, column=1, padx=5)
        
        # Generated Password Display
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(self.root, textvariable=self.password_var, font=("Helvetica", 14), width=30, state="readonly", justify="center")
        self.password_entry.pack(pady=20)
        
        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg=bg_color)
        btn_frame.pack(pady=10)
        
        # Generate Button
        generate_btn = tk.Button(btn_frame, text="Generate Password", font=font_main, bg=btn_color, fg="white", activebackground="#45a049", activeforeground="white", command=self.generate_password, width=15)
        generate_btn.grid(row=0, column=0, padx=10, pady=5)
        
        # Copy Button
        copy_btn = tk.Button(btn_frame, text="Copy Password", font=font_main, bg="#2196F3", fg="white", activebackground="#0b7dda", activeforeground="white", command=self.copy_password, width=15)
        copy_btn.grid(row=0, column=1, padx=10, pady=5)
        
        # Reset Button
        reset_btn = tk.Button(self.root, text="Reset", font=font_main, bg="#f44336", fg="white", activebackground="#da190b", activeforeground="white", command=self.reset_app, width=10)
        reset_btn.pack(pady=10)

    def generate_password(self):
        try:
            length = self.length_var.get()
            if length < 4:
                messagebox.showerror("Invalid Length", "Password length should be at least 4.")
                return
            if length > 128:
                messagebox.showerror("Invalid Length", "Password length should not exceed 128.")
                return
            
            # Define character sets
            lower = string.ascii_lowercase
            upper = string.ascii_uppercase
            digits = string.digits
            symbols = string.punctuation
            
            # Combine all sets
            all_characters = lower + upper + digits + symbols
            
            # Ensure at least one character from each set is included
            password_list = [
                random.choice(lower),
                random.choice(upper),
                random.choice(digits),
                random.choice(symbols)
            ]
            
            # Fill the rest of the password length
            password_list += random.choices(all_characters, k=length - 4)
            
            # Shuffle to ensure randomness
            random.shuffle(password_list)
            
            # Join list into string
            password = "".join(password_list)
            
            # Display generated password
            self.password_var.set(password)
            
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer for the length.")

    def copy_password(self):
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update() # Keeps the clipboard content after the app is closed
            messagebox.showinfo("Copied", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Empty", "No password to copy! Please generate one first.")
            
    def reset_app(self):
        self.length_var.set(12)
        self.password_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
