
from  flask import Flask,render_template,request

app =Flask(__name__)

@app.route('/')

def Login_Page():
    return render_template("home.html")

@app.route('/login_page',methods = ['POST','GET'])
def login():
    if request.method == 'POST':
        n=request.form.get('name')
        r=request.form.get('regno')
        br=request.form.get('branch_dept')
        y=request.form.get("year")
        return render_template("login_page.html",name=n,reg_no=r,branch_dept=br,year=y )

if __name__ == "__main__":
    app.run(debug=True,port=5001)


