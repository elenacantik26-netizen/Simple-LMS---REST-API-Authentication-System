from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI

from core.api_auth import router as auth_router
from core.api_courses import router as courses_router

api = NinjaAPI(
    title="LMS REST API",
    description="API untuk Capstone Project dengan JWT dan RBAC",
    version="1.0.0"
)

api.add_router("/auth", auth_router)
api.add_router("/courses", courses_router)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', api.urls), 
]