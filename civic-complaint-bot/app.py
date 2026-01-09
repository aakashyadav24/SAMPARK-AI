from dotenv import load_dotenv
load_dotenv()

import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
import speech_recognition as sr
from gemini_utils import extract_details_with_gemini

class ComplaintBotApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Live Civic Complaint Bot")
        self.geometry("600x650")

        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        self.is_listening = False

        self.record_button = ttk.Button(self, text="Start Recording", command=self.toggle)
        self.record_button.pack(pady=10)

        self.transcript = scrolledtext.ScrolledText(self, height=6)
        self.transcript.pack(fill=tk.BOTH, expand=True)

        self.status = ttk.Label(self, text="Idle")
        self.status.pack()

    def toggle(self):
        if self.is_listening:
            return
        self.is_listening = True
        threading.Thread(target=self.listen, daemon=True).start()

    def listen(self):
        with self.microphone as src:
            audio = self.recognizer.listen(src)
            text = self.recognizer.recognize_google(audio)
            self.transcript.insert(tk.END, text)
            result = extract_details_with_gemini(text)
            self.status.config(text=str(result))
        self.is_listening = False

if __name__ == "__main__":
    app = ComplaintBotApp()
    app.mainloop()