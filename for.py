from flask import Flask,render_template
App=Flask('__name__')
@App.route('/')
def index():
    courses=[
        "Python",
        "Java",
        "C++",  
    ]
    return render_template('item.html',courses=courses)
if __name__=='__main__':
    App.run(debug=True)