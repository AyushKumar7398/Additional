from pydantic import BaseModel

class User(BaseModel):
    id:str
    name:str
    is_active:bool

inputData={
    "id":"123",
    "name":"ayush",
    "is_active":True
}

user=User(**inputData)
print(user)