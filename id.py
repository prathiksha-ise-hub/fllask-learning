from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/price/<float:amount>')
def user(amount):
    return f"welcome to {amount} Page"
if __name__=="__main__":
    app.run(debug=True)