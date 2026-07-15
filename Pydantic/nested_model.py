from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : int

class Patient(BaseModel):
    name : str
    age : int
    gender : str
    address : Address

def insert_patient(patient: Patient):
    print(patient.name)
    print(patient.address)
    print(patient.address.city)
    print(patient.address.pin)

address_info= {'city':'Roha','state':'Maharashtra','pin': 459}

address1= Address(**address_info)

patient_info= {'name':'Yash','age':22,'gender':'Male','address':address1}

patient1= Patient(**patient_info)

insert_patient(patient1)

