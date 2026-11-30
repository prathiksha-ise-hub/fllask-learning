from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return "Hello, World!"
@app.route("/about")
def about():
    return "welcome to about  Page"
@app.route("/contact")
def contact():
    return "welcome to contact Page"
if __name__ == "__main__":
    app.run(debug=True)
