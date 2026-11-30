from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/files/<file_path>')
def files(file_path):
    return f"welcome to {file_path} Page"
if __name__=="__main__":
    app.run(debug=True)