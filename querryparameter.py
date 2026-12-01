from flask import Flask,request
app=Flask(__name__)
@app.route('/search')
def search():
    query = request.args.get('query',"quest")
    course=request.args.get('course',"python")
    return f"Search Query: {query} is course: {course}"
if __name__=="__main__":
    app.run(debug=True)