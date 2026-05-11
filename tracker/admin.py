from django.contrib import admin

from .models import Course, ProjectAssignment, Student


admin.site.register(Course)
admin.site.register(Student)
admin.site.register(ProjectAssignment)
