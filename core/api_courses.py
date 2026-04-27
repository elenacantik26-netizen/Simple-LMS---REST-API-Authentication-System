from ninja import Router
from ninja.pagination import paginate
from core.models import Course
from core.schemas import CourseSchemaIn, CourseSchemaOut
from core.security import JWTAuth
from core.permissions import is_instructor, is_admin

router = Router()

@router.get("", response=list[CourseSchemaOut])
@paginate
def list_courses(request):
    return Course.objects.all()

@router.post("", auth=JWTAuth(), response=CourseSchemaOut)
@is_instructor
def create_course(request, payload: CourseSchemaIn):
    course = Course.objects.create(
        title=payload.title,
        description=payload.description,
        instructor=request.user
    )
    return course

@router.patch("/{course_id}", auth=JWTAuth(), response=CourseSchemaOut)
@is_instructor
def update_course(request, course_id: int, payload: CourseSchemaIn):
    course = Course.objects.get(id=course_id)
    if course.instructor != request.user and request.user.role != 'admin':
        return 403, {"message": "Bukan pemilik course"}
    
    course.title = payload.title
    course.description = payload.description
    course.save()
    return course