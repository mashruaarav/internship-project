import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    """
    Function to calculate the BMI based on user input for weight and height.
    It includes error handling and updates the GUI with the result and category.
    """
    try:
        # Retrieve input values from entry fields
        weight_str = weight_entry.get()
        height_str = height_entry.get()

        # Check for empty inputs
        if not weight_str or not height_str:
            messagebox.showwarning("Input Error", "Please enter both weight and height.")
            return

        # Convert input strings to floats
        weight = float(weight_str)
        height_cm = float(height_str)

        # Validate that inputs are positive numbers
        if weight <= 0 or height_cm <= 0:
            messagebox.showwarning("Input Error", "Weight and height must be greater than zero.")
            return

        # Calculate BMI (Weight in kg / Height in meters squared)
        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        # Determine the BMI health category and corresponding text color
        if bmi < 18.5:
            category = "Underweight"
            color = "#f39c12"  # Orange
        elif 18.5 <= bmi <= 24.9:
            category = "Normal Weight"
            color = "#2ecc71"  # Green
        elif 25 <= bmi <= 29.9:
            category = "Overweight"
            color = "#e67e22"  # Dark Orange
        else:
            category = "Obese"
            color = "#e74c3c"  # Red

        # Update the result labels with calculated BMI and category
        result_bmi_label.config(text=f"BMI: {bmi:.1f}")
        result_category_label.config(text=f"Category: {category}", fg=color)

    except ValueError:
        # Handle cases where the input is not a valid number (e.g., text or special characters)
        messagebox.showerror("Input Error", "Please enter valid numeric values only.")

def reset_fields():
    """
    Function to clear input fields and reset the result labels.
    """
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_bmi_label.config(text="BMI: --")
    result_category_label.config(text="Category: --", fg="#333333")

# --- Main Window Setup ---
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("350x450")
root.configure(bg="#f4f7f6")
root.resizable(False, False) # Prevent window resizing for consistent layout

# Define common fonts
font_title = ("Segoe UI", 20, "bold")
font_label = ("Segoe UI", 12)
font_entry = ("Segoe UI", 12)
font_result = ("Segoe UI", 14, "bold")

# Title Label
title_label = tk.Label(root, text="BMI Calculator", font=font_title, bg="#f4f7f6", fg="#2c3e50")
title_label.pack(pady=(20, 10))

# --- Input Frame ---
input_frame = tk.Frame(root, bg="#f4f7f6")
input_frame.pack(pady=10)

# Height Input
height_label = tk.Label(input_frame, text="Height (cm):", font=font_label, bg="#f4f7f6")
height_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

height_entry = tk.Entry(input_frame, font=font_entry, width=15, justify="center")
height_entry.grid(row=0, column=1, padx=10, pady=10)

# Weight Input
weight_label = tk.Label(input_frame, text="Weight (kg):", font=font_label, bg="#f4f7f6")
weight_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

weight_entry = tk.Entry(input_frame, font=font_entry, width=15, justify="center")
weight_entry.grid(row=1, column=1, padx=10, pady=10)

# --- Button Frame ---
button_frame = tk.Frame(root, bg="#f4f7f6")
button_frame.pack(pady=20)

# Calculate Button
calc_btn = tk.Button(button_frame, text="Calculate BMI", font=("Segoe UI", 12, "bold"), bg="#3498db", fg="white", 
                     width=12, relief="flat", cursor="hand2", command=calculate_bmi)
calc_btn.grid(row=0, column=0, padx=10)

# Reset Button
reset_btn = tk.Button(button_frame, text="Reset", font=("Segoe UI", 12, "bold"), bg="#95a5a6", fg="white", 
                      width=10, relief="flat", cursor="hand2", command=reset_fields)
reset_btn.grid(row=0, column=1, padx=10)

# --- Result Frame ---
result_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="groove")
result_frame.pack(pady=10, padx=20, fill="both", expand=True)

result_title = tk.Label(result_frame, text="Your Result", font=("Segoe UI", 14), bg="#ffffff", fg="#7f8c8d")
result_title.pack(pady=(10, 5))

result_bmi_label = tk.Label(result_frame, text="BMI: --", font=font_result, bg="#ffffff", fg="#333333")
result_bmi_label.pack(pady=5)

result_category_label = tk.Label(result_frame, text="Category: --", font=font_result, bg="#ffffff", fg="#333333")
result_category_label.pack(pady=(5, 10))

# Start the Tkinter event loop
root.mainloop()
