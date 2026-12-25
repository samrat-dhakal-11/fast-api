from pydantic import  BaseModel
from typing import Optional

class Adress(BaseModel):
    
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    
    name: str
    gender: Optional[str] = None
    age: int
    address: Adress

address_dict={'city':'bharatpur','state':"bagmati",'pin':'44200'}
address1=Adress(**address_dict)

patient_dict={'name':'samrat','gender':'Male','age':20,'address':address1}
patient1=Patient(**patient_dict)


print("dictonary:\n")
temp=patient1.model_dump()
print(temp)
print(type(temp),'\n')

print("json:\n")
json=patient1.model_dump_json()
print(json)
print(type(json),'\n')


print("dictonary(include):\n")
temp=patient1.model_dump(include=['name'])
print(temp)
print(type(temp),'\n')

print("dictonary(exclude):\n")
temp=patient1.model_dump(exclude=['name'])
print(temp)
print(type(temp),'\n')

print("dictonary(exclude for nested):\n")
temp=patient1.model_dump(exclude={'address':['state']})
print(temp)
print(type(temp),'\n')

print("Exclude Unset:\n")
patient_dict2={'name':'samrat','age':20,'address':address1}
patient2=Patient(**patient_dict2)


print("dictonary(exclude unset):\n")
temp=patient2.model_dump(exclude_unset=True)
print(temp)
print(type(temp),'\n')
