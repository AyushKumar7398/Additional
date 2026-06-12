from pydantic import BaseModel,ConfigDict #type :ignore
from typing import List
from datetime import datetime


class Address(BaseModel):
    street:str
    city:str
    zip_code:str

class User(BaseModel):
    id:int
    name:str
    email:str
    is_active:bool=True
    createdAt:datetime
    address:Address
    tags:List[str]=[]
    model_config=ConfigDict(
        json_encoders={datetime :lambda v:v.strftime('%d-%m-%Y %H:%M:%S')}
    )

# create a user instance


user= User(
    id=1,
    name="ayush",
    email="akm209@gmail.com",
    is_active=True,
    createdAt=datetime(2023,2,15,23,30),
    address= Address(street="charBagh",city="lucknow",zip_code="121Ag"),
    tags=["hallo","gfdew","ggh","premium"]
)

#Using model_dump()->dict

python_dict= user.model_dump()
print(python_dict)

print("========\n")
#using model_dump_json()

json_str =user.model_dump_json()
print(json_str)

