from fastapi import FastAPI,Path,HTTPException,Query
import json


app=FastAPI()

def load_data():
  with open('patients.json','r') as f:
    data=json.load(f)
  return data

@app.get("/")
def hello():
  return {'message':'Patients Management System API'}

@app.get("/about")
def about():
  return {'message':'A fully functional API to manage your patients records'}

@app.get("/view")
def view():
  data=load_data()
  return data

@app.get("/patient/{patient_id}")
def patient_info(patient_id:str=Path(...,description="Patient Id of patients",examples="P001")):
  data=load_data()
  if patient_id in data:
    return data[patient_id]
  raise HTTPException(status_code=404,detail="Patients id not found")

@app.get("/sort")
def sort(sort_by:str=Query(...,description="Sort the data on the basis of filed "),order_by:str=Query("asc",description="Sort on order of asc or desc")):
  if sort_by not in ['age','height','weight','bmi']:
    raise HTTPException(status_code=400,detail=f"Incorrect field by user {sort_by}")
  if order_by not in ['asc','desc']:
    raise HTTPException(status_code=400,detail="Inavlid order should be asc or desc")

  data=load_data()
  sort_order=True if order_by=="desc" else False
  sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)

  return sorted_data
