from flask import Flask,request,render_template
from datetime import datetime
import requests



app = Flask(__name__)

@app.route("/")
def home():
    day_of_week = datetime.now().strftime("%A")
    return render_template("index.html",day=day_of_week) 

@app.route("/submit", methods=['POST'])
def login():    
    form_data = dict(request.form)
    requests.post("http://0.0.0.0:9000/submit",json=form_data)
    print(form_data)
    return "Data Submitted Successfully"

if __name__ == '__main__':
   app.run(host='0.0.0.0',port=8000,debug=True)






