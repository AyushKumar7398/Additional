from pydantic import BaseModel,Field
from typing import Optional
class employeeModel(BaseModel):
    id:int
    name:str=Field(...,min_length=3 ,max_length=50,description="Employee Name",example="Ayush kumar")
        
    
    department:Optional[str]= "General"
    salery: float =Field(... ,ge=10000
        
    )


