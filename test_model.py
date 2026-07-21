from typing import List, Optional
from pydantic import BaseModel, EmailStr


class User(BaseModel):
  name: str
  age: int
  email: str
  phone: Optional[str] = None  # Optional field
  skills: List[str] = []  # List of items


# Create an instance with multiple types of data
user = User(
    name="Suman",
    age=20,
    email="suman@example.com",
    phone="9876543210",
    skills=["Python", "SQL", "FastAPI"],
)

print(user)