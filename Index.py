from flask import Flask,request,render_template

app = Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
  nama = ""
  if request.method == "POST":
    nama = request.form.GET("nama")

  return render_template("Index.html")
app.run(debug=True)
  