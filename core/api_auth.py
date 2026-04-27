from ninja import Router
from django.contrib.auth.hashers import make_password, check_password
from core.models import User
from core.schemas import UserCreate, UserResponse, TokenResponse
from core.security import create_jwt_token, JWTAuth
from datetime import timedelta

router = Router()

@router.post("/register", response=UserResponse)
def register(request, payload: UserCreate):
    user = User.objects.create(
        username=payload.username,
        password=make_password(payload.password),
        role=payload.role
    )
    return user

@router.post("/login", response=TokenResponse)
def login(request, payload: UserCreate):
    user = User.objects.filter(username=payload.username).first()
    if not user or not check_password(payload.password, user.password):
        return 401, {"message": "Kredensial tidak valid"}
    
    access_token = create_jwt_token(user.id, user.role, timedelta(minutes=60))
    refresh_token = create_jwt_token(user.id, user.role, timedelta(days=7))
    
    return {"access_token": access_token, "refresh_token": refresh_token}

@router.get("/me", auth=JWTAuth(), response=UserResponse)
def get_me(request):
    return request.user