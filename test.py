from flask import *

# imitilizing /creating flask app
app=Flask(__name__)

# print(app)
# print(__name__)


# Routing which should start with a slash in quotes "/"
@app.route("/api/home")
def home():
    return jsonify({"message":"Welcome to HOME API!"})

@app.route("/api/products")
def products():
    return jsonify({"message":"Welcome to Produts API"})

@app.route("/api/sum")
def sum():
    num1=29
    num2=56
    sum=num1+num2
    return jsonify({"Answer":sum})

@app.route("/api/calc", methods=["POST"])
def calc():
    number1=request.form["number1"]
    number2=request.form["number2"]
    sum=int(number1)+int(number2)
    return jsonify({"Answer":sum})

if __name__=='__main__':
    app.run(debug=True)
