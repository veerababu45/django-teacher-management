
from django.urls import path
from . import views

urlpatterns = [

    # Display all teachers
    path("", views.teachers_list, name="all-teachers"),

    # Add teacher
    path("add_teachers/", views.add_teachers, name="addteachers"),

    # Delete teacher
    path("delete/<int:id>/", views.delete_teacher, name="delete"),

    # Update teacher
    path("update-teacher/<int:id>/", views.update_teacher, name="update"),

]
