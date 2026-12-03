from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    vertexai=True,
    project="privacy-agent-508213",
    location="global",
)

prompt = "Explain about AI in three lines"
response = client.models.generate_content_stream(
    model="gemini-3.6-flash",
    contents=prompt,
)

for chunk in response:
    if chunk.text:
        print(chunk.text, end="", flush=True)