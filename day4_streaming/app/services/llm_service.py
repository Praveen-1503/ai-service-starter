from google import genai
from app.schemas.resume import Resume
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
        vertexai=True,
        project="privacy-agent-508213",
        location="global"
    )

async def stream_gemini_response(prompt : str):
    response = client.models.generate_content_stream(
        model="gemini-3.6-flash",
        contents=prompt,
    )

    for chunk in response:
        if chunk.text:
            yield f"data: {chunk.text}\n\n"