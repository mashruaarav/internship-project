# Project Report: Password Generator

## 1. Objective
The primary objective of this project is to develop a secure, user-friendly **Password Generator** application. In today's digital age, relying on weak or reused passwords poses a significant security risk. This application helps users generate strong, random passwords that are difficult to crack. It is designed to be accessible to everyone via a clean Graphical User Interface (GUI), providing the necessary functionality to customize password lengths and instantly copy the generated passwords to the clipboard for ease of use.

## 2. Features
- **Customizable Length**: Users can define the exact length of the desired password (ranging from 4 to 128 characters).
- **Strong Randomness**: Automatically includes a mix of uppercase letters, lowercase letters, numerical digits, and special symbols to ensure maximum security.
- **Graphical User Interface (GUI)**: Built using Tkinter to provide a simple, clean, and intuitive window rather than a console application.
- **One-Click Copy**: A built-in "Copy Password" button saves the generated string directly to the system clipboard, eliminating manual selection and copying errors.
- **Validation and Error Handling**: The application alerts users with descriptive error messages if invalid input is provided or if a copy is attempted without generating a password.
- **Reset Functionality**: Allows users to clear the generated password and reset the length to the default value instantly.

## 3. Technologies Used
- **Programming Language**: Python 3.x
- **GUI Framework**: `tkinter` (Standard Python GUI library)
- **Standard Libraries Used**:
  - `string`: To access constants like `ascii_letters`, `digits`, and `punctuation`.
  - `random`: To randomly select characters from the defined character sets and shuffle the final password.
  - `tkinter.messagebox`: To display informative pop-up dialogs to the user.

## 4. Algorithm
The step-by-step logic to generate the password is as follows:
1. **Input Retrieval**: Get the desired password length ($N$) from the Tkinter Spinbox.
2. **Validation**: Check if $N \ge 4$ and $N \le 128$. If not, throw an error.
3. **Character Sets Definition**: Define lists for lowercase, uppercase, digits, and special characters.
4. **Mandatory Inclusion**: Randomly pick exactly one character from each of the four categories to ensure the password meets standard complexity requirements. Add these 4 characters to the `password_list`.
5. **Remaining Characters**: Combine all four character sets into a single `all_characters` pool. Randomly pick $(N - 4)$ characters from this pool and append them to `password_list`.
6. **Shuffling**: Shuffle the `password_list` to remove any predictable patterns (e.g., the first character always being lowercase).
7. **String Conversion**: Join the `password_list` into a single string.
8. **Output Display**: Set the final string to the Tkinter Entry variable, which updates the GUI display.

## 5. Source Code Explanation
The application is structured inside a class `PasswordGeneratorApp` to keep the code organized and object-oriented.

- **`__init__(self, root)`**: 
  Initializes the main window, sets up the geometry, and applies basic styling. It packs the Title, the Spinbox for length input (`self.length_spinbox`), the read-only Entry for displaying the password (`self.password_entry`), and the buttons (Generate, Copy, Reset).

- **`generate_password(self)`**: 
  The core logic function. It retrieves the length, validates it, and uses the `random` and `string` modules to construct a secure password based on the algorithm detailed above. It handles `ValueError` in case of malformed inputs.

- **`copy_password(self)`**: 
  Checks if a password has been generated. If yes, it clears the system clipboard (`self.root.clipboard_clear()`) and appends the generated password (`self.root.clipboard_append()`). It also displays a success messagebox.

- **`reset_app(self)`**: 
  Resets the `length_var` back to the default of 12 and clears the `password_var`.

## 6. Output Screenshots
*(Note: Please insert your screenshots below prior to final submission)*

**Figure 1:** Main Application Window (Default State)
*(Insert Screenshot Here)*

**Figure 2:** Application displaying a randomly generated password of length 12
*(Insert Screenshot Here)*

**Figure 3:** Validation Error Message (e.g., if length is less than 4)
*(Insert Screenshot Here)*

## 7. Conclusion
This project successfully demonstrates the creation of a practical utility software using Python. It bridges basic programming concepts like loops, random generation, and string manipulation with more advanced concepts such as Object-Oriented Programming (OOP) and Event-Driven GUI programming. The Password Generator is robust, handles unexpected inputs gracefully, and produces highly secure passwords that enhance digital security.

## 8. Future Enhancements
While the current application is fully functional, it could be extended in the future by adding:
1. **Complexity Toggles**: Allow users to explicitly include or exclude numbers, symbols, or uppercase letters via Checkbuttons.
2. **Password Strength Meter**: A visual indicator (like a progress bar) showing how "strong" the generated password is.
3. **Password History**: A secure internal list that temporarily stores the last 5 generated passwords during the session.
4. **Dark Mode Toggle**: A feature to switch the GUI theme between Light and Dark mode for better visual ergonomics.
