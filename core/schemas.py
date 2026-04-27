from ninja import Schema
from datetime import datetime

class UserCreate(Schema):
    username: str
    password: str
    role: str = 'student'

class UserResponse(Schema):
    id: int
    username: str
    role: str

class TokenResponse(Schema):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class CourseSchemaIn(Schema):
    title: str
    description: str

class CourseSchemaOut(Schema):
    id: int
    title: str
    description: str
    instructor_id: int
    created_at: datetime