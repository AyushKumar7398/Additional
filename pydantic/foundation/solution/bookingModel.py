from pydantic import BaseModel,field_validator,computed_field

class Todo(BaseModel):
    user_id:int
    room_id:int
    nights:int
    rate_per_night:float

    @field_validator("nights")
    def night_length(cls,val):
        if val <1:
            raise ValueError ("nights must be greater or equal to 1")
        return val
    
    @computed_field
    @property
    def total_amount(self)->float:
        return self.nights*self.rate_per_night
    
inputData={
    "user_id":121,
    "room_id":112,
    "nights":1,
    "rate_per_night":200
} 

todo =Todo(**inputData)
print(todo)
