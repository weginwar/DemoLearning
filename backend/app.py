from flask import Flask,request
from pymongo.mongo_client import MongoClient
from dotenv import load_dotenv
import os
# mongodb+srv://<db_username>:<db_password>@silverbeast.s7c1yge.mongodb.net/
load_dotenv()

# Create a new client and connect to the server
mongo_uri = os.getenv("mongo_URI")  
          
print(mongo_uri)
client = MongoClient(mongo_uri)
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)
db = client.test_database
collection = db.test_collection     



app = Flask(__name__)

 

@app.route("/submit", methods=['POST'])
def login():    
    form_data =  dict(request.json)
    collection.insert_one(form_data)
    print(form_data)
    return "Data Submitted Successfully"
          


@app.route('/view')
def view():
    data=collection.find()
    data = list(data)
    for item in data:
        del item['_id']
    data = {
        'data':data
        }
    return  data

# @app.route('/api/<name>')
# def pName(name):
#      if(len(name)>5):
#         return f"Name is too long,{len(name)}"
#      else:
#         return f"Hello, {name}"

# @app.route("/api")
# def name():
#     name = request.values.get('name')
#     age  = request.values.get('age')
#     return {
#         "name": name,
#         "age": age
#     }
if __name__ == '__main__':
   app.run(host='0.0.0.0',port=9000,debug=True)






