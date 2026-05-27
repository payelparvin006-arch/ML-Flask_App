from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the ML Deployment using Flask API!"


#API route
@app.route('/predict')
def predict():
    studentdetails = {
        'name' :'Mark',
        'course' :'Gen AI',
        'collegename' : 'ABC University'
    }
    return jsonify(studentdetails)

if __name__ =='__main__':
    app.run(debug=True)