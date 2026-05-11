from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("courses/", views.course_list, name="course_list"),
    path("courses/add/", views.course_create, name="course_add"),
    path("courses/<int:course_id>/edit/", views.course_update, name="course_edit"),
    path(
        "courses/<int:course_id>/delete/",
        views.course_delete,
        name="course_delete",
    ),
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.student_create, name="student_add"),
    path("students/<int:student_id>/edit/", views.student_update, name="student_edit"),
    path(
        "students/<int:student_id>/delete/",
        views.student_delete,
        name="student_delete",
    ),
    path("assignments/", views.assignment_list, name="assignment_list"),
    path("assignments/add/", views.assignment_create, name="assignment_add"),
    path(
        "assignments/<int:assignment_id>/edit/",
        views.assignment_update,
        name="assignment_edit",
    ),
    path(
        "assignments/<int:assignment_id>/delete/",
        views.assignment_delete,
        name="assignment_delete",
    ),
]
