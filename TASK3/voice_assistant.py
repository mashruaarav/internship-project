import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import threading
import sys

class VoiceAssistantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Voice Assistant")
        self.root.geometry("600x600")
        self.root.configure(bg="#2c3e50")
        self.root.resizable(False, False)

        # Initialize Text-to-Speech engine
        self.engine = pyttsx3.init()
        voices = self.engine.getProperty('voices')
        # Setting voice to female or male depending on system, usually index 0 is male, 1 is female
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)
        else:
            self.engine.setProperty('voice', voices[0].id)
        self.engine.setProperty('rate', 170) # speaking rate

        self.is_listening = False
        self.recognizer = sr.Recognizer()

        self.setup_ui()
        
        # Initial greeting
        self.root.after(1000, self.initial_greeting)

    def setup_ui(self):
        # Title Label
        title_label = tk.Label(self.root, text="Voice Assistant", font=("Helvetica", 20, "bold"), bg="#2c3e50", fg="white")
        title_label.pack(pady=10)

        # Chat Area
        self.chat_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, width=65, height=18, font=("Arial", 11), bg="#ecf0f1", fg="#2c3e50")
        self.chat_area.pack(pady=10)
        self.chat_area.config(state=tk.DISABLED)

        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#2c3e50")
        btn_frame.pack(pady=10)

        self.btn_listen = tk.Button(btn_frame, text="Start Listening", font=("Helvetica", 12, "bold"), bg="#27ae60", fg="white", width=15, command=self.start_listening)
        self.btn_listen.grid(row=0, column=0, padx=10)

        self.btn_stop = tk.Button(btn_frame, text="Stop", font=("Helvetica", 12, "bold"), bg="#c0392b", fg="white", width=15, state=tk.DISABLED, command=self.stop_listening)
        self.btn_stop.grid(row=0, column=1, padx=10)

        # Text Input Area (Fallback for no microphone)
        input_frame = tk.Frame(self.root, bg="#2c3e50")
        input_frame.pack(pady=10)

        self.text_input = tk.Entry(input_frame, font=("Arial", 12), width=45)
        self.text_input.grid(row=0, column=0, padx=10)
        self.text_input.bind("<Return>", self.send_text_command)

        self.btn_send = tk.Button(input_frame, text="Send", font=("Helvetica", 11, "bold"), bg="#3498db", fg="white", width=10, command=self.send_text_command)
        self.btn_send.grid(row=0, column=1, padx=5)

    def send_text_command(self, event=None):
        """Handle text input commands"""
        query = self.text_input.get().strip().lower()
        if query:
            self.text_input.delete(0, tk.END)
            self.update_chat("You", query)
            threading.Thread(target=self.execute_command, args=(query,), daemon=True).start()

    def update_chat(self, sender, message):
        """Thread-safe way to update the chat area"""
        self.chat_area.config(state=tk.NORMAL)
        if sender == "You":
            self.chat_area.insert(tk.END, f"{sender}: {message}\n", "user")
        else:
            self.chat_area.insert(tk.END, f"{sender}: {message}\n", "bot")
        
        self.chat_area.tag_config("user", foreground="#2980b9")
        self.chat_area.tag_config("bot", foreground="#d35400")
        
        self.chat_area.see(tk.END)
        self.chat_area.config(state=tk.DISABLED)

    def speak(self, audio):
        """Convert text to speech and update UI"""
        self.root.after(0, self.update_chat, "Assistant", audio)
        self.engine.say(audio)
        self.engine.runAndWait()

    def initial_greeting(self):
        hour = datetime.datetime.now().hour
        greeting = ""
        if 0 <= hour < 12:
            greeting = "Good Morning!"
        elif 12 <= hour < 18:
            greeting = "Good Afternoon!"
        else:
            greeting = "Good Evening!"
        
        threading.Thread(target=self.speak, args=(f"{greeting} I am your voice assistant. How can I help you today?",), daemon=True).start()

    def listen_command(self):
        """Listen to the microphone and convert to text"""
        try:
            with sr.Microphone() as source:
                self.root.after(0, self.update_chat, "System", "Listening... (or type your command below)")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                try:
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    self.root.after(0, self.update_chat, "System", "Recognizing...")
                    query = self.recognizer.recognize_google(audio, language='en-in')
                    self.root.after(0, self.update_chat, "You", query)
                    return query.lower()
                except sr.WaitTimeoutError:
                    pass
                except sr.UnknownValueError:
                    self.root.after(0, self.update_chat, "System", "Sorry, I did not catch that.")
                except sr.RequestError:
                    self.root.after(0, self.update_chat, "System", "Network error. Please check your connection.")
                except Exception as e:
                    self.root.after(0, self.update_chat, "System", f"Error: {e}")
        except AttributeError:
            self.root.after(0, self.update_chat, "System", "Microphone not found (PyAudio missing). Please type your command below.")
            # Wait a bit to avoid an infinite loop spinning too fast
            self.root.after(2000)
            self.stop_listening()
        except Exception as e:
            self.root.after(0, self.update_chat, "System", f"Microphone error: {e}")
            self.stop_listening()
        return "none"

    def execute_command(self, query):
        """Process the recognized text and execute actions"""
        if 'wikipedia' in query:
            self.speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                self.speak("According to Wikipedia")
                self.speak(results)
            except wikipedia.exceptions.DisambiguationError:
                self.speak("The search query is too ambiguous. Please be more specific.")
            except wikipedia.exceptions.PageError:
                self.speak("No matching Wikipedia page found.")
            except Exception:
                self.speak("Could not fetch Wikipedia results at the moment.")
        
        elif 'open google' in query:
            self.speak("Opening Google")
            webbrowser.open("google.com")
            
        elif 'open youtube' in query:
            self.speak("Opening YouTube")
            webbrowser.open("youtube.com")
            
        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {strTime}")
            
        elif 'date' in query:
            strDate = datetime.datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today's date is {strDate}")
            
        elif 'search' in query:
            search_term = query.replace("search", "").strip()
            self.speak(f"Searching for {search_term} on Google")
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
            
        elif 'hello' in query or 'hi' in query:
            self.speak("Hello! How can I help you?")
            
        elif 'how are you' in query:
            self.speak("I am fine, thank you! How are you doing?")
            
        elif 'exit' in query or 'quit' in query or 'stop' in query:
            self.speak("Goodbye! Have a great day.")
            self.root.after(0, self.stop_listening)
            self.root.after(2000, self.root.quit)
        
        elif query != "none":
            self.speak("I am not sure how to respond to that.")

    def run_assistant(self):
        """Main loop for the background thread"""
        while self.is_listening:
            query = self.listen_command()
            if query != "none":
                self.execute_command(query)
        self.root.after(0, self.update_chat, "System", "Stopped listening.")

    def start_listening(self):
        """Starts the assistant thread"""
        self.btn_listen.config(state=tk.DISABLED)
        self.btn_stop.config(state=tk.NORMAL)
        self.is_listening = True
        
        # Run listening process in a separate thread to keep GUI responsive
        threading.Thread(target=self.run_assistant, daemon=True).start()

    def stop_listening(self):
        """Stops the assistant thread"""
        self.is_listening = False
        self.btn_listen.config(state=tk.NORMAL)
        self.btn_stop.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceAssistantApp(root)
    
    # Graceful exit handling
    def on_closing():
        app.is_listening = False
        root.destroy()
        sys.exit()
        
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()
