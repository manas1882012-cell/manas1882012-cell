import tkinter as tk
from tkinter import scrolledtext
from google import genai
import pyttsx3
import threading

# =========================
# CONFIG
# =========================
API_KEY = "AIzaSyCvcntYeTzTsXejqH1vAVYgvvoMvWg7lzA"
MODEL = "models/gemini-flash-latest"

client = genai.Client(api_key=API_KEY)

engine = pyttsx3.init()
engine.setProperty("rate", 170)

# =========================
# SPEAK FUNCTION
# =========================
def speak(text):
    engine.say(text)
    engine.runAndWait()

# =========================
# AI RESPONSE
# =========================
def get_ai_response(user_text):
    user_text = user_text.lower().strip()

    if user_text in ["hi", "hello", "hey"]:
        return "Hi 👋"

    response = client.models.generate_content(
        model=MODEL,
        contents=user_text
    )
    return response.text

# =========================
# SEND MESSAGE
# =========================
def send_message():
    user_text = entry.get()
    if not user_text:
        return

    chat_box.insert(tk.END, f"You: {user_text}\n")
    entry.delete(0, tk.END)

    def process():
        try:
            ai_text = get_ai_response(user_text)
            chat_box.insert(tk.END, f"Jarvis: {ai_text}\n\n")
            chat_box.see(tk.END)
            speak(ai_text)
        except Exception as e:
            chat_box.insert(tk.END, f"Error: {e}\n")

    threading.Thread(target=process).start()

# =========================
# GUI
# =========================
root = tk.Tk()
root.title("Jarvis AI")
root.geometry("600x600")
root.configure(bg="#1e1e1e")

chat_box = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 12),
    bg="#252526",
    fg="white"
)
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(
    root,
    font=("Segoe UI", 12),
    bg="#333333",
    fg="white"
)
entry.pack(padx=10, pady=5, fill=tk.X)

send_btn = tk.Button(
    root,
    text="Send",
    font=("Segoe UI", 12),
    command=send_message,
    bg="#007acc",
    fg="white"
)
send_btn.pack(pady=5)

# ENTER key support
root.bind("<Return>", lambda event: send_message())

# =========================
# START GREETING
# =========================
def start_greeting():
    greeting = "Hey, I'm Jarvis. How can I help you?"
    chat_box.insert(tk.END, f"Jarvis: {greeting}\n\n")
    speak(greeting)

threading.Thread(target=start_greeting).start()

# =========================
# RUN
# =========================
root.mainloop()
