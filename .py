from google import genai

client = genai.Client(api_key="AIzaSyCvcntYeTzTsXejqH1vAVYgvvoMvWg7lzA")

response = client.models.generate_content(
    model="models/gemini-flash-lite-latest",
    contents="What is a balanced diet?"
)

print(response.text)
