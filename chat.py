from google import genai
import speech_recognition as sr  # type: ignore
import pyttsx3


# =========================
# CONFIG
# =========================
API_KEY = "AIzaSyCvcntYeTzTsXejqH1vAVYgvvoMvWg7lzA"
MODEL = "gemini-2.5-flash"

client = genai.Client(api_key=API_KEY)

engine = pyttsx3.init()
recognizer = sr.Recognizer()


# =========================
# SPEAK FUNCTION
# =========================
def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()


# =========================
# TEST API KEY
# =========================
def test_api():
    print("\nTesting API key...")
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents="Reply OK"
        )
        print("API Response:", response.text)
        print("✅ API KEY IS WORKING\n")
    except Exception as e:
        print("❌ API TEST FAILED")
        print(e)


# =========================
# TEXT CHAT MODE
# =========================
def text_chat():
    print("\nText Chat Mode (type exit to stop)\n")
    while True:
        user = input("You: ")
        if user.lower() in ["exit", "quit"]:
            break

        response = client.models.generate_content(
            model=MODEL,
            contents=user
        )

        print("AI:", response.text)


# =========================
# VOICE CHAT MODE
# =========================
def voice_chat():
    print("\nVoice Mode (say something)...")

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)

        response = client.models.generate_content(
            model=MODEL,
            contents=text
        )

        speak(response.text)

    except Exception as e:
        print("Voice error:", e)


# =========================
# MAIN MENU
# =========================
def main():
    while True:
        print("""
============================
AI ASSISTANT MENU
============================
1. Test API Key
2. Text Chat
3. Voice Chat
4. Exit
============================
""")
        choice = input("Choose (1-4): ")

        if choice == "1":
            test_api()
        elif choice == "2":
            text_chat()
        elif choice == "3":
            voice_chat()
        elif choice == "4":
            print("Bye 👋")
            break
        else:
            print("Invalid choice")


# =========================
# RUN
# =========================
if __name__ == "__main__":
    main()
