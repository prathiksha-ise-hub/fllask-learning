from flask import Flask
from uuid import UUID
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/students/<uuid:student_id>')
def student(student_id):
    return f"Student ID: {student_id}"
if __name__=="__main__":
    app.run(debug=True)
