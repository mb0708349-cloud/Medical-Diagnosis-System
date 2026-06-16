from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained files
model = joblib.load("medical_diagnosis_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")
label_encoder = joblib.load("label_encoder.pkl")

# Load disease info
df = pd.read_csv("medical.csv")

disease_lookup = {}

for _, row in df.iterrows():

    disease = str(row["Disease Prediction"])

    if disease not in disease_lookup:

        disease_lookup[disease] = {
            "medicine": str(row["Recommended Medicines"]),
            "advice": str(row["Advice"])
        }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    symptoms = data.get("symptoms", "").strip()

    if not symptoms:
        return jsonify({
            "error": "Please enter symptoms"
        })

    vector = tfidf.transform([symptoms])

    prediction = model.predict(vector)

    disease = label_encoder.inverse_transform(
        prediction
    )[0]

    info = disease_lookup.get(
        disease,
        {
            "medicine": "Not available",
            "advice": "Consult doctor"
        }
    )

    return jsonify({
        "predicted_disease": disease,
        "recommended_medicine": info["medicine"],
        "advice": info["advice"]
    })

if __name__ == "__main__":
    app.run(debug=True)