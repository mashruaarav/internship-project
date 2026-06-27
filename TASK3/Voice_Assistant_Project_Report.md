# Project Report: Voice Assistant Using Python

## 1. Objective
The objective of this project is to develop a desktop-based Voice Assistant application using Python. This application is capable of understanding human speech through the microphone, processing the spoken commands, and performing various tasks such as answering queries, searching Wikipedia, opening websites, and fetching the current time and date. The assistant interacts with the user via Text-to-Speech (TTS) and a graphical user interface (GUI) built with Tkinter, ensuring an interactive and user-friendly experience.

## 2. Features
- **Speech Recognition**: Understands English commands spoken by the user.
- **Text-to-Speech (TTS)**: Replies to the user with an audible voice.
- **Graphical User Interface (GUI)**: A visually appealing desktop window to start/stop the assistant and view the conversation log.
- **Web Navigation**: Can open popular websites like Google and YouTube.
- **Information Retrieval**: Performs searches on Google and fetches summaries from Wikipedia.
- **Utility Commands**: Can provide the current system time and date.
- **Background Processing**: The listening and speaking processes run on a separate thread to ensure the GUI remains responsive.

## 3. Technologies Used
- **Programming Language**: Python 3
- **GUI Framework**: Tkinter (Standard Python interface to the Tcl/Tk GUI toolkit)
- **External Libraries**:
  - `SpeechRecognition`: For capturing and recognizing audio.
  - `pyttsx3`: For text-to-speech conversion offline.
  - `pyaudio`: To access the microphone hardware.
  - `wikipedia`: To query Wikipedia for information.
- **Standard Libraries**:
  - `datetime`: To fetch system time and date.
  - `webbrowser`: To open URLs in the default web browser.
  - `threading`: To handle the assistant logic asynchronously and avoid freezing the GUI.

## 4. Algorithm
1. **Initialize Application**: Set up the Tkinter GUI window, initialize the text-to-speech engine (`pyttsx3`), and configure the speech recognizer (`speech_recognition`).
2. **Start Assistant Thread**: When the "Start Listening" button is clicked, a background thread starts running to listen for commands.
3. **Listen for Input**: Use `pyaudio` and `SpeechRecognition` to capture microphone input. Wait for a phrase or stop after a timeout.
4. **Speech to Text**: Send the captured audio to Google's Speech Recognition API to convert it to text.
5. **Command Processing**: Convert the text to lowercase and check against predefined keywords (e.g., "wikipedia", "open google", "time", "date").
6. **Execution**:
    - If a keyword matches, execute the corresponding action (e.g., fetch Wikipedia summary, open a browser, read out time).
    - If no keyword matches, notify the user.
7. **Text to Speech**: The assistant speaks the response using `pyttsx3` and logs the conversation in the GUI.
8. **Loop**: Repeat steps 3-7 until the user says "stop", "exit", or clicks the "Stop" button.

## 5. Working
- Upon launching the application, the GUI appears with a chat area and control buttons.
- The assistant gives an initial greeting based on the time of day.
- The user clicks the **Start Listening** button, which activates the microphone.
- The system listens for commands (displaying "Listening..." and "Recognizing...").
- The spoken command appears in the text area labeled "You: [Command]".
- The assistant processes the command, displays the response in the text area labeled "Assistant: [Response]", and speaks it out loud.
- If the user says "Open Google", the default browser opens `google.com`.
- If the user clicks the **Stop** button, the microphone is deactivated.

## 6. Source Code Explanation
- **`VoiceAssistantApp` Class**: Encapsulates the entire application.
- **`__init__`**: Sets up the GUI window properties and initializes the TTS engine (`pyttsx3`). It configures the voice property to select a suitable voice (male/female).
- **`setup_ui`**: Creates the Tkinter widgets including labels, the `ScrolledText` chat area, and the "Start Listening" / "Stop" buttons.
- **`update_chat`**: A thread-safe method to append new messages to the Tkinter text area from the background thread using `root.after()`.
- **`speak`**: Takes a string, updates the chat area, and uses `engine.say()` to pronounce the text.
- **`listen_command`**: Uses the `Microphone` class to capture audio and `recognize_google` to convert it to text. It includes exception handling for connection errors or unrecognizable speech.
- **`execute_command`**: A series of `if-elif` statements that map user phrases to specific functions (e.g., opening a browser, searching Wikipedia).
- **`start_listening` / `stop_listening`**: Methods to toggle the assistant's active state and start the background listening loop (`run_assistant`) using the `threading` module.

## 7. Screenshots
*(Placeholder for project screenshots. Students should add images here before submission.)*

- **Screenshot 1**: The initial UI state when the application is launched.
- **Screenshot 2**: The assistant actively listening and displaying the conversation log.
- **Screenshot 3**: The assistant successfully returning a Wikipedia search result.

## 8. Conclusion
This project successfully demonstrates the integration of various Python libraries to create a functional and interactive Voice Assistant. By incorporating a graphical user interface, the user experience is significantly enhanced compared to standard command-line programs. This project provides a solid foundation in working with APIs, threading, and GUI development in Python.

## 9. Future Enhancements
- **Natural Language Processing (NLP)**: Integrate advanced AI models like OpenAI's API or local LLMs to handle complex conversations instead of relying on hardcoded keywords.
- **System Automation**: Add capabilities to control system functions like adjusting volume, opening local applications, or managing files.
- **Wake Word Detection**: Implement continuous listening for a specific wake word (e.g., "Hey Assistant") instead of requiring button clicks, using a library like `Porcupine`.
- **Customization Settings**: Allow users to change the assistant's voice, speaking speed, and GUI theme directly from the application.
