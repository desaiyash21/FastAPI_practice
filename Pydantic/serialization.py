from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : int

class Patient(BaseModel):
    name : str
    age : int
    gender : str = 'Male'
    address : Address

def insert_patient(patient: Patient):
    print(patient.name)
    print(patient.address)
    print(patient.gender)
    print(patient.address.city)
    print(patient.address.pin)

address_info= {'city':'Roha','state':'Maharashtra','pin': 459}

address1= Address(**address_info)

patient_info= {'name':'Yash','age':22,'address':address1}

patient1= Patient(**patient_info)

# insert_patient(patient1)

# temp= patient1.model_dump() #exports entire python dict

# temp= patient1.model_dump(include=['name','age'])

# temp= patient1.model_dump(exclude=['name','age'])

temp= patient1.model_dump(exclude_unset=True) # excludes the fields which are not set at the time of object creation

# temp= patient1.model_dump(exclude={'address':['state']})

# temp= patient1.model_dump_json()

print(temp)
print(type(temp))

