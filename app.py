from flask import Flask

app = Flask(__name__) # create an object of flask class

@app.route('/') # decorator to specify the route for the home page
def home():
    return "This is HOME PAGE"

@app.route('/aboutus')
def aboutus():
    return "This is a ABOUT US page"

@app.route('/services')
def services():
    return "This is a SERVICES page"

#Dynamic routing
@app.route('/student/<name>')
def student(name):
    return f"hello {name}"

if __name__ == '__main__':
    app.run(debug=True)