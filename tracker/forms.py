from django import forms

from .models import Course, ProjectAssignment, Student


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault("class", "form-check-input")
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.setdefault("class", "form-select")
            else:
                field.widget.attrs.setdefault("class", "form-control")


class CourseForm(BootstrapModelForm):
    class Meta:
        model = Course
        fields = ["name", "code"]


class StudentForm(BootstrapModelForm):
    class Meta:
        model = Student
        fields = ["first_name", "last_name", "student_number"]


class ProjectAssignmentForm(BootstrapModelForm):
    class Meta:
        model = ProjectAssignment
        fields = ["student", "course", "topic", "deadline", "is_submitted"]
        widgets = {
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }
