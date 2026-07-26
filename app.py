from fastapi import FastAPI
from pydantic import BaseModel,Field
from fastapi import status, HTTPException

app = FastAPI(title="My FastAPI Application", description="This is a sample FastAPI application.", version="1.0.0")

@app.get("/")
def read_root(): 
    return {"Hello": "World"}

@app.get("/makesh")
def root():
    return {"message":"World"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "type":str(type(user_id))}

@app.get("/search")
def search(q: str = None,page: int = 1, limit: int = 10):
    return {"q": q, "page": page, "limit": limit}

class UserCreate(BaseModel):
    name: str
    email: str
    age: int | None = None

@app.post("/users/")
def create_user(payload: UserCreate):
    return {"Created": True,"user": payload.model_dump(),"age": payload.age}

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, description="The name of the product must be at least 1 character long.")  
    price: float = Field(..., gt=0, description="The price must be greater than zero.")
    stock: int = Field(ge=0, description="The stock must be greater than or equal to zero.")


@app.post("/products/")
def create_product(payload: ProductCreate):
    return {"Created": True, "product": payload.model_dump()}

@app.post("/items/", status_code=status.HTTP_201_CREATED)
def create_item():
    return {"Created": True}

FAKE_DB = { 1:"makesh", 2:"suresh", 3:"ramesh"}

@app.get("/users/db/{user_id}", status_code=status.HTTP_200_OK)
def user_from_db(user_id: int): 
    if(user_id not in FAKE_DB):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return {"user_id": user_id, "name": FAKE_DB[user_id]}