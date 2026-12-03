from google import genai
from dotenv import load_dotenv
from schemas import Resume

load_dotenv()

client = genai.Client(
    vertexai=True,
    location="global"
)

prompt = "Extract the necessary infrmation from the resume and return it in JSON format according to the Resume schema."

with open("PraveenResume.pdf", "rb") as f:
    resume_content = f.read()

media = genai.types.Part.from_bytes(
    data=resume_content,
    mime_type="application/pdf",
)

response = client.models.generate_content_stream(
    model="gemini-3.6-flash",
    contents=[prompt, media],
    config=genai.types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Resume
    )
)

for chunk in response:
    print(chunk.text, end="", flush=True)
