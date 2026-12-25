from pydantic import BaseModel,Field,computed_field
from fastapi import FastAPI
from typing import Literal,Annotated
import pickle
import pandas as pd

#import the ml model

with open('model.pkl','rb') as f:
    model=pickle.load(f)
    
    
app=FastAPI()


#pydantic moel to validate incoming data
class USerInput(BaseModel):
    age:Annotated[int,Field(...,gt=0,lt=120,description="Age of the USer")]
    weight:Annotated[float,Field(...,gt=0,description="Weight of the USer")]
    height:Annotated[float,Field(...,gt=0,lt=2.5,description="Height of the USer")]
    income_lpa:Annotated[float,Field(...,gt=0,description="Annual Salary of the User")]
    smoker: Annotated[bool, Field(..., description='Is user a smoker')]
    city: Annotated[str, Field(..., description='The city that the user belongs to')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description='Occupation of the user')]
    
    @computed_field
    @property
    def bmi(self) -> float:
        return (round(self.weight/(self.height**2),2))
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"