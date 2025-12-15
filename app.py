
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

print("Loading model...")
model = joblib.load("hypertension_model.pkl")
print("Model loaded successfully")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    X = np.array([[ 
        data["Age"],
        data["Salt_Intake"],
        data["Stress_Score"],
        data["Physical_Activity"],
        data["BMI"],
        data["Alcohol_Consumption"],
        data["Sleep_Duration"],
        data["Diet_Quality"],
        data["Family_History"],
        data["Smoking_Status"]
    ]])

    pred = model.predict(X)[0]
    result = "Has Hypertension" if pred == 1 else "No Hypertension"

    return jsonify({"prediction": result})

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(host="127.0.0.1", port=5000, debug=False)
