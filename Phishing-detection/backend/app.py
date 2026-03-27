from flask import Flask, render_template, request
from flask_cors import CORS
import joblib
import os
import numpy as np
from scipy.sparse import hstack
from utils import extract_features

app = Flask(__name__, 
            template_folder="../templates",
            static_folder="../static")

CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model = joblib.load(os.path.join(BASE_DIR, "model/model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "model/vectorizer.pkl"))

# -------------------
# ROUTES
# -------------------

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/input')
def analyze():
    return render_template("input.html")

@app.route('/predict', methods=['POST'])
def predict():
    url = request.form['url']

    X_text = vectorizer.transform([url])
    X_features = np.array([extract_features(url)])

    X = hstack([X_text, X_features])

    prediction = model.predict(X)[0]
    result = "Phishing" if prediction == 1 else "Legitimate"

    return render_template("result.html", result=result)

# -------------------

if __name__ == '__main__':
    app.run(debug=True)