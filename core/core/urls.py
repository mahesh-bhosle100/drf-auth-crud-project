from django.contrib import admin
from django.urls import path

from user.views import (
    student_list, 
    student_detail, 
    login_view, 
    signup_view, 
    logout_view
)

urlpatterns = [
    path('admin/', admin.site.urls),
    

    path("auth/signup/", signup_view, name="signup"),
    path("auth/login/", login_view, name="login"),
    path("auth/logout/", logout_view, name="logout"),


    path("students/", student_list, name="student-list"),
    

    path("students/<int:pk>/", student_detail, name="student-detail"),
]