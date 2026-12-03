from dotenv import load_dotenv
from google import genai
from app.schemas.resume import Resume

load_dotenv()  

client = genai.Client(
    vertexai=True,
    project="privacy-agent-508213",
    location="global"
)

prompt = "Analyze the resume and return the necessary information in the specified format."
def analyze_resume(pdf_bytes : bytes):
    resume_pdf = genai.types.Part.from_bytes(
        data=pdf_bytes,
        mime_type="application/pdf"
    )

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=[prompt, resume_pdf],
        config=genai.types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Resume
        )
    )

    return response.parsed