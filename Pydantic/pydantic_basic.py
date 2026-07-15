from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name :Annotated[str,Field(max_length=50, title='Name of the patient', description='Give the name of the patient less than 50 chars', examples=['Yash','Raj'])]
    age : int = Field(gt=18, lt=70)
    weight : Annotated[float, Field(gt=0, strict=True)]
    email: EmailStr
    linkedin_url: AnyUrl
    # married : bool = False #setting default value as False
    married : Annotated[bool, Field(default=False, description='Is the patient married or not')]
    allergies: Optional[List[str]] = Field(max_length=5)
    contact_details: Dict[str,str]

def insert_patient(patient : Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted")

# patient_info= {'name': 'yash','age': 22, 'weight': 70.5, 'married': False, 'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','phone':'6789753649'}}

patient_info= {'name': 'yash','age': 22, 'weight': 70.5, 'email':'abc@gmail.com','linkedin_url':'http://linkedin.com/123','allergies':['pollen','dust'],'contact_details':{'phone':'6789753649'}}

patient1= Patient(**patient_info)

insert_patient(patient1)