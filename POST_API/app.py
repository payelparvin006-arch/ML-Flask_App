from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the ML Deployment using Flask API!"

@app.route('/predict', methods =['POST'])
def predict():
    data = request.json
    name = data['name']
    return jsonify({'User name': name})

if __name__ =='__main__':
    app.run(debug=True)

