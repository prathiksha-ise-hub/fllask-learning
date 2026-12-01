from flask import Flask,render_template
app=Flask('__name__')
@app.route('/')
def index():
    is_log_in=False
    marks=90
    return render_template('index.html',is_log_in=is_log_in, marks=marks)
if __name__=='__main__':
    app.run(debug=True)
