from pydantic import BaseModel, ConfigDict, EmailStr

class CreateUser(BaseModel):
    name: str
    email: EmailStr
    password:str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    name: str
    email: EmailStr
    id: int

    model_config = ConfigDict(from_attributes=True)

