from pydantic import BaseModel, Field, EmailStr, AnyUrl, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name : str
    email : EmailStr
    age : int
    weight : float
    hieght : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight/(self.hieght**2),2)

def insert_patient(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.hieght)
    print('bmi',patient.bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

patient_info = {'name': 'Yash','email':'abc@icici.com','age':'22','weight':70.4,'hieght':1.75,'married':False,'allergies':['pollen','dust'],'contact_details':{'phone':'7489578379','address':'Roha'}}

patient1= Patient(**patient_info)

insert_patient(patient1)