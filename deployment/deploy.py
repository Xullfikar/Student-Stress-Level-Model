from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app, resources={r"/predict": {"origins": "http://127.0.0.1:5500"}})

joblib_model = joblib.load("../model/knn.joblib")
scaler = joblib.load("../model/scaler.joblib")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    data_list = data["data"]
    print(data_list)
    input_data = np.array(data_list).reshape(1, -1)
    input_data = scaler.transform(input_data)
    data_selected = input_data[:, [0, 2, 4, 5]]
    prediction = joblib_model.predict(data_selected)
    if(prediction[0] == 0):
        predic = "low"
    elif(prediction[0] == 1):
        predic = "moderate"
    elif(prediction[0] == 2):
        predic = "high"
    
    return jsonify({
            'predict': predic
    })

if __name__ == '__main__':
    app.run(debug=True)