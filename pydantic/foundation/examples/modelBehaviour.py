from pydantic import BaseModel,Field,field_validator,model_validator,computed_field 

class User(BaseModel):
    username:str

    @field_validator("username")
    def username_length(cls,val):
        if len(val)<4:
            raise ValueError ("username must be atleast 4 characters")
        return val
    
class SignUp(BaseModel):
    
    password:str=Field(...,min_length=8,max_length=16)
    confirm_password:str

    @model_validator(mode="after")
    def password_match(cls,val):
        if val.password != val.confirm_password:
            raise ValueError ("password did not match")
        return val
    
class product(BaseModel):
    price:float
    quantity:int

    @computed_field
    @property
    def total_price(self)->float:
        return self.price*self.quantity
