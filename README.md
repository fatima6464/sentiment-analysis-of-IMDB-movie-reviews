🎬 CinePulse — AI Movie Sentiment Analyzer
Python FastAPI License

CinePulse is a FastAPI-based AI web application that analyzes the sentiment of movie reviews using Natural Language Processing (NLP) and Machine Learning. It features a sleek frontend UI and a robust backend API for real-time sentiment prediction.

🚀 Features
🔍 Sentiment Analysis (Positive / Negative)
🧠 ML Model (TF-IDF + Classifier)
⚡ FastAPI Backend with REST API
🎨 Modern Frontend UI (HTML, TailwindCSS, JavaScript)
🌐 CORS Enabled for frontend integration
📊 Interactive Results & Animations
🛠 Tech Stack
Backend

Python 3.10+
FastAPI
Uvicorn
Scikit-learn
Joblib
NLTK
BeautifulSoup4
Contractions
Frontend

HTML5
TailwindCSS
JavaScript
📁 Project Structure
sentiment_analysis_website_application/
├── main.py                 # FastAPI application
├── preprocessor.py         # Text preprocessing logic
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── models/
│   ├── sentiment_model.pkl
│   └── tfidf_vectorizer.pkl
├── static/
│   ├── index.html          # Frontend UI
│   ├── style.css
│   └── images/
└── .gitignore              # Excludes venv/, __pycache__/
⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/fatima6464/sentiment_analysis_website_application.git
cd sentiment_analysis_website_application
2️⃣ Create & Activate Virtual Environment
Windows (PowerShell)

python -m venv venv
.\venv\Scripts\Activate
Mac/Linux

python3 -m venv venv
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
If requirements.txt is missing, install manually:

pip install fastapi uvicorn scikit-learn joblib nltk beautifulsoup4 contractions pydantic
4️⃣ Download NLTK Data
python -c "import nltk; nltk.download(['punkt','stopwords','averaged_perceptron_tagger','wordnet'])"
5️⃣ Run the Application
python -m uvicorn main:app --reload
🌐 Access the Application
Open your browser at http://127.0.0.1:8000 to access the application.
API Documentation: http://localhost:8000/docs
API Root: http://localhost:8000/
📡 API Endpoints
POST /predict
Request Body

{
  "text": "This movie was absolutely amazing!"
}
Response

{
  "sentiment": 1
}
1 → Positive
0 → Negative
⚠️ Troubleshooting
Issue	Solution
Port 8000 in use	uvicorn main:app --reload --port 8080
ModuleNotFoundError	pip install missing-module-name
NLTK data missing	Run Step 4 above
Models not found	Ensure models/ folder exists with .pkl files
"uvicorn not found"	Use python -m uvicorn main:app --reload
🎥 Preview
CinePulse Interface Cinematic interface for sentiment analysis

👩‍💻 Author
Fatima Nadeem BS Computer Science Student AI & Web Development Enthusiast

GitHub: @fatima6464
Email: fatimanadeem4064@gmail.com
📄 License
This project is for educational purposes. Feel free to fork, improve, and experiment.

✨ CinePulse — Feel the emotion behind every review.