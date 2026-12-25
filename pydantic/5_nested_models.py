from pydantic import  BaseModel

class Adress(BaseModel):
    
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    
    name: str
    gender: str
    age: int
    address: Adress

address_dict={'city':'bharatpur','state':"bagmati",'pin':'44200'}
address1=Adress(**address_dict)

patient_dict={'name':'samrat','gender':'Male','age':20,'address':address1}
patient1=Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.pin)