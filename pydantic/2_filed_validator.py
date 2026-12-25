from pydantic import BaseModel, EmailStr,AnyUrl,field_validator,Field
from typing import List, Dict, Optional, Annotated



from pydantic import BaseModel, EmailStr, AnyUrl, field_validator
from typing import Dict


class Patient(BaseModel):
    name: str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight: float
    married: bool
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()
    
    
    @field_validator('age',mode='after')
    @classmethod
    def validate_age(cls,value):
        if 0<value<120:
            return value
        else:
            raise ValueError("Age should between 0 - 120")            
        


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('updated')

patient_info = {'name':'hari', 'email':'abc@hdfc.com', 'linkedin_url':'http://linkedin.com/3333', 'age': '30', 'weight': 75.2,'married':False,'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)