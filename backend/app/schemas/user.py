from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    email: str
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str
    role: Optional[str] = "client"

class UserDB(UserBase):
    id: int
    role: str

    class Config:
        orm_mode = True