from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI(title="AI Voice Detector API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Temporary demo prediction
    confidence = random.randint(85, 97)
    prediction = random.choice(["AI Generated", "Human Voice"])

    return {
        "filename": file.filename,
        "prediction": prediction,
        "confidence": confidence
    }