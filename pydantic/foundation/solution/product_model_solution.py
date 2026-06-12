from pydantic import BaseModel

#create a product model with id,name,price,in_stock

class ProductModel(BaseModel):
    id:int
    name:str
    price:int
    in_stock:bool=True


inputData={
    "id":123,
    "name":"upstock",
    "price":213,
    "in_stock":False
    
}

product=ProductModel(**inputData)
print(product)