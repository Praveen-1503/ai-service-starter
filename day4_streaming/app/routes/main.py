from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from streaming.app.services.llm_service import stream_gemini_response
from streaming.app.schemas.schema import ChatRequest

app = FastAPI()

@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    return StreamingResponse(
        stream_gemini_response(request.prompt),
        media_type="text/event-stream"
    )