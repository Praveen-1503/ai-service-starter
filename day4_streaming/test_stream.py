from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import time 

app = FastAPI()

def generate_text():
    words = ["Hello", " I", " am", " streaming"]

    for word in words:
        yield f"data : {word}\n\n"
        time.sleep(2)  # Simulate a delay between words

@app.get("/stream")
def stream():
    return StreamingResponse(generate_text(), media_type="text/event-stream")
