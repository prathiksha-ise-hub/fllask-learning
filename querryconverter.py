from flask import Flask,request
app=Flask(__name__)
@app.route('/')
def home():
    querry=request.args.get('query')
    course=request.args.get('course')
    return f'Query: {querry}, Course: {course}'
if __name__=="__main__":
    app.run(debug=True)