from flask import Flask,request
app=Flask(__name__)
@app.route('/search')
def search():
    query = request.args.get('query',"quest")
    return f"Search Query: {query}"
if __name__=="__main__":
    app.run(debug=True)