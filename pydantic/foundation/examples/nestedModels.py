from pydantic import BaseModel
from typing import List,Optional


class Address(BaseModel):
    street:str
    city:str
    postal_code:str

class User(BaseModel):
    id:int
    name:str
    address:Address  #nested to address

class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[List["Comment"]] = None #it is called forward referencing

Comment.model_rebuild() #used for forward reference

address= Address(
    street= "panchgali",
    city="banglore",
    postal_code="121ab"

)

user=User(
    id=312,
    name="jugnu hassan",
    address=address
)

print(user)
comment=Comment(
    id=123,
    content="god blast me",
    replies =[Comment(id=213,content="sure"),Comment(id=34 , content="why not bless",replies=[Comment(id=121,content="because i want to be blast")])]
)

print(comment)
