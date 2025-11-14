from typing import List, Optional
from pydantic import BaseModel, EmailStr, ConfigDict, Field

class AuthorCreate(BaseModel):
    name:str =Field(min_lenght=1,max_length=100)
    email:EmailStr
    year_started:int =Field(ge=1000,le=2100)

class AuthorRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:int
    name:str
    email:EmailStr
    year_started:int

class AuthorPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    year_started: Optional[int] = Field(default=None, ge=1800, le=2100)

class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    pages: int = Field(ge=1, le=100_000)
    author_id: int = Field(ge=1)

class BookCreateForAuthor(BaseModel):
    title:str

class BookRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:int
    title:str
    Authorid=int


    
    