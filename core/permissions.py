from functools import wraps
from ninja.errors import HttpError

def role_required(allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(request, *args, **kwargs):
            if not hasattr(request, 'user') or request.user.role not in allowed_roles:
                raise HttpError(403, "Anda tidak memiliki izin untuk mengakses resource ini.")
            return func(request, *args, **kwargs)
        return wrapper
    return decorator

is_admin = role_required(['admin'])
is_instructor = role_required(['instructor', 'admin'])
is_student = role_required(['student', 'admin'])