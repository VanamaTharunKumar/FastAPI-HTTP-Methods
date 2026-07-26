from fastapi import FastAPI
import json
app=FastAPI()

#POST example
@app.post("/create/{id}/{name}/{age}")
def create(id,name,age):
    with open('data.json','r') as file:
        data=json.load(file)
    data[id]={
        "id":id,
        "name":name,
        "age":age
    }

    with open('data.json','w') as file:
        json.dump(data,file,indent=4)
    return True

#GET example
@app.get("/retrieve/{id}")
def retrieve(id):
    with open('data.json','r') as file:
        data=json.load(file)
    return {
        "id":data[id]["id"],
        "name":data[id]["name"],
        "age":data[id]["age"]
    }

#PUT example
@app.put("/update/{id}/{age}")
def update(id,age):
    with open('data.json','r') as file:
        data=json.load(file)
    data[id]["age"]=age
    with open('data.json','w') as file:
        json.dump(data,file,indent=4)
    return True

#DELETE example
@app.delete("/delete/{id}")
def delete(id):
    with open('data.json','r') as file:
        data=json.load(file)
    del data[id]
    with open('data.json','w') as file:
        json.dump(data,file,indent=4)
    return True