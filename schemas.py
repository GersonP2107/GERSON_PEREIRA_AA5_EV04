from pydantic import BaseModel, EmailStr
from typing import Optional

# Esquema base para User
class UserBase(BaseModel):
    name: str
    email: str

# Esquema para crear usuario (POST)
class UserCreate(UserBase):
    pass

# Esquema para actualizar usuario (PUT)
class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None

# Esquema para respuesta (incluye id)
class UserResponse(UserBase):
    id: int
    
    class Config:
        from_attributes = True