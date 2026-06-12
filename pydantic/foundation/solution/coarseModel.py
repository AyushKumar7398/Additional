from pydantic import BaseModel
from typing import List,Optional

class Lesson(BaseModel):
    name:str

class Module(BaseModel):
    module_name:str
    lesson:Optional[List]=None

class Coarse(BaseModel):
    course_id:str
    name:str
    module:List[Module]

coarse=Coarse(
    course_id="121Ab",
    name="b-tech",
    module=[Module(module_name="physics",lesson=[Lesson(name="quantum"),Lesson(name="radio"),Lesson(name="mechanics"),Lesson(name="optics")])]

)
print(coarse)