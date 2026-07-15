from pydantic import BaseModel, Field, EmailStr, AnyUrl, field_validator
from typing import List, Dict

class Patient(BaseModel):
    name : str
    email : EmailStr
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):

        valid_domains= ['hdfc.com','icici.com']

        domain= value.split('@')[-1]

        if domain not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after') #after type coersion
    @classmethod
    def validate_age(cls,value):

        if 0< value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')

def insert_patient(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

patient_info = {'name': 'Yash','email':'abc@icici.com','age':'22','weight':70.4,'married':False,'allergies':['pollen','dust'],'contact_details':{'phone':'7489578379','address':'Roha'}}

patient1= Patient(**patient_info)

insert_patient(patient1)