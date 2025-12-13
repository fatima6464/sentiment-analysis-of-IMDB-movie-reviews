from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from preprocessor import RobustIMDBPreprocessor
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("static/index.html")


# Load trained components
model = joblib.load("models/sentiment_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")
preprocessor = RobustIMDBPreprocessor()  # simpler than loading pickle

class InputText(BaseModel):
    text: str

@app.post("/predict")
def predict_sentiment(data: InputText):
    cleaned = preprocessor.preprocess(data.text)
    transformed = vectorizer.transform([cleaned])
    prediction = int(model.predict(transformed)[0])  # convert to native int
    return {"sentiment": prediction}


@app.get("/")
def root():
    return {"message": "Sentiment API is running!"}
