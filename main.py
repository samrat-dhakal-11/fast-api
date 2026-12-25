"""
CRUD

C=Create(Post)
R=Request(Get)
U=Updtae(Put)
D=Delete(Delete)


"""



from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional
import json

app=FastAPI()

class Patient(BaseModel):
  id: Annotated[str,Field(...,description="Id of the patient",examples=['P001','P002'])]
  name: Annotated[str,Field(...,description="Name of the Patient")]
  city: Annotated[str,Field(...,description="City where the patients lives")]
  age: Annotated[int,Field(...,gt=0,lt=120,description="Age of the Patient")]
  gender: Annotated[Literal['male','female','others'],Field(...,description="Gender of the Patient")]
  height: Annotated[float,Field(...,gt=0,description="Height of the Patient in mtrs")]
  weight: Annotated[float,Field(...,description="Weight of the Patient in kgs")]
  
  @computed_field
  @property
  def bmi(self) -> float:
    bmi=round(self.weight/(self.height**2),2)
    return bmi
  
  @computed_field
  @property
  def verdict(self) -> str:
    
    if self.bmi < 18.5:
      return 'UnderWeight'
    
    elif self.bmi < 25:
      return "Normal"
    
    elif self.bmi < 30:
      return 'OverWeight'
    
    else:
      return 'Obese'
    
    
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


def load_data():
  
  with open('patients.json','r') as f:
    data=json.load(f)
    
  return data

def save_data(data):
  
  with open('patients.json','w') as f:
    json.dump(data,f)

#R=Request(Get)

#info
@app.get("/")
def hello():
  
  return {'message':'Patients Management System API'}


#about
@app.get("/about")
def about():
  
  return {'message':'A fully functional API to manage your patients records'}


#view
@app.get("/view")
def view():
  
  data=load_data()
  return data


#particular patient info
@app.get("/patient/{patient_id}")
def patient_info(patient_id:str=Path(...,description="Patient Id of patients",examples="P001")):
  
  data=load_data()
  
  if patient_id in data:
    return data[patient_id]
  
  raise HTTPException(status_code=404,detail="Patients id not found")


#sort patient in asc or desc order 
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



#C=Create(Post)

#creating new patients
@app.post("/create")
def create_patient(patient: Patient):
  
  # load existing data
  data=load_data()
  
  #check data againts existing data
  if patient.id in data:
    raise HTTPException(status_code=400,detail="Patient already exists")
  
  #new patient add in in existing data
  data[patient.id]=patient.model_dump(exclude=['id'])
  
  # save into json file
  save_data(data)
  
  return JSONResponse(status_code=201,content={'message':'Patient created sucessfully'})



#U=Updtae(Put)

#edit patient info
@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
  
  data=load_data()
  
  if patient_id not in data:
    raise HTTPException(status_code=404,detail="Patient not found")
  
  exisiting_patient_info=data[patient_id]
  
  updated_patient_info=patient_update.model_dump(exclude_unset=True)
  
  for key,value in updated_patient_info.items():
    exisiting_patient_info[key]=value
    
    
  #existing_patient_info ->Pydantic Object -> updated bmi + verdict
  exisiting_patient_info['id']=patient_id
  patient_pydantic_obj=Patient(**exisiting_patient_info)
  
  #pydantic data to dictonary
  exisiting_patient_info=patient_pydantic_obj.model_dump(exclude=['id'])
  
  #add this dict to data  
  data[patient_id]=exisiting_patient_info
  
  save_data(data)
  
  return JSONResponse(status_code=200,content={'message':'Patient updated'})





#D=Delete(Delete)

#deleting patients info
@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
  
  #load the data
  data=load_data()
  
  if patient_id not in data:
    raise HTTPException(status_code=400,detail="Patient not found")
  
  del data[patient_id]
  
  save_data(data)
  
  return JSONResponse(status_code=200,content={'message':"Patient Deleted"})