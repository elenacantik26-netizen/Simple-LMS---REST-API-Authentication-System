import jwt
from datetime import datetime, timedelta
from django.conf import settings
from ninja.security import HttpBearer
from core.models import User

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = "HS256"

def create_jwt_token(user_id: int, role: str, expires_delta: timedelta):
    expire = datetime.utcnow() + expires_delta
    payload = {"user_id": user_id, "role": role, "exp": expire.timestamp()}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

class JWTAuth(HttpBearer):
    def authenticate(self, request, token):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user = User.objects.get(id=payload["user_id"])
            request.user = user
            return token
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
            return None