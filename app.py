import os 
import joblib 
import pandas as pd 
from flask import Flask, request, jsonify 
import logging 

app = Flask(__name__)
logging.basicConfig(level=logging.INFO) 

try:
    scaler = joblib.load('fintech_scaler.pkl')
    model = joblib.load('sme_knn_model.pkl')
    encoder = joblib.load('job_encoder.pkl')
    logging.info("All Fintech models loaded successfully.")
except Exception as e:
    logging.error(f"Error loading models: {e}") 

def validate_input(data): 
    equired = ['age', 'balance', 'day', 'duration', 'campaign']
    for field in required:
        if field not in data:
            return False, f"Missing field: {field}"
    return True, None

@app.route('/predict_sme_group', methods=['POST'])
def predict_sme_group(): 
    content = request.get_json()
    if not content:
        return jsonify({"error": "No input data provided"}), 400

    is_valid, error_msg = validate_input(content)
    if not is_valid:
        return jsonify({"error": error_msg}), 422

    try:
        input_df = pd.DataFrame([content]) 
        scaled_data = scaler.transform(input_df)
        group_id = model.predict(scaled_data)[0] 
        escriptions = {
            0: "High-Stability SME (Low Risk)",
            1: "High-Growth/High-Churn (Moderate Risk)",
            2: "Volatile Cash Flow (High Monitoring)",
            3: "Institutional/Mature SME (Standard Risk)"
        }

        return jsonify({
            "status": "success",
            "peer_group": int(group_id),
            "risk_profile": descriptions.get(group_id, "Unknown"),
            "input_received": content
        })

    except Exception as e:
        logging.error(f"Prediction error: {e}")
        return jsonify({"error": "Internal Processing Error"}), 500

if __name__ == '__main__': 
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True) 