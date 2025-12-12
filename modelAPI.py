from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    text = data.get("text")   # get the input text

    # model expects a list of strings
    prediction = model.predict([text])[0]

    return jsonify({"prediction": prediction})

if __name__ == '__main__':
    model = joblib.load("nlp.pkl")
    app.run(debug=True)
