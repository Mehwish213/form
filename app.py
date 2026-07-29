from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    result=None
    if request.method=="POST":
        name=request.form["name"]
        age=int(request.form["age"])
        result=f"Hello {name}! Next year you will be {age+1}."
    return render_template("index.html",result=result)
if __name__=="__main__":
    app.run(debug=True)
