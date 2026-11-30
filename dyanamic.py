from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return "Hello, World!"
@app.route("/users")
def users():
    return "welcome to user Page"
@app.route("/users/<username>")
def user(username):
    return f"welcome to {username} Page"
@app.route("/students/<usn>/<course>")
def students(usn, course):
    return f"welcome to {usn} Page of {course} course"
if __name__ == "__main__":
    app.run(debug=True)
