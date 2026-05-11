from datetime import date

from django.shortcuts import get_object_or_404, redirect, render

from .forms import CourseForm, ProjectAssignmentForm, StudentForm
from .models import Course, ProjectAssignment, Student


def home(request):
	context = {
		"course_count": Course.objects.count(),
		"student_count": Student.objects.count(),
		"assignment_count": ProjectAssignment.objects.count(),
	}
	return render(request, "tracker/home.html", context)


def course_list(request):
	courses = Course.objects.all().order_by("code")
	return render(request, "tracker/course/list.html", {"courses": courses})


def course_create(request):
	if request.method == "POST":
		form = CourseForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect("course_list")
	else:
		form = CourseForm()

	return render(
		request,
		"tracker/course/form.html",
		{"form": form, "title": "Add Course"},
	)


def course_update(request, course_id):
	course = get_object_or_404(Course, pk=course_id)
	if request.method == "POST":
		form = CourseForm(request.POST, instance=course)
		if form.is_valid():
			form.save()
			return redirect("course_list")
	else:
		form = CourseForm(instance=course)

	return render(
		request,
		"tracker/course/form.html",
		{"form": form, "title": "Edit Course"},
	)


def course_delete(request, course_id):
	course = get_object_or_404(Course, pk=course_id)
	if request.method == "POST":
		course.delete()
		return redirect("course_list")

	return render(
		request,
		"tracker/course/confirm_delete.html",
		{"object": course, "title": "Delete Course"},
	)


def student_list(request):
	students = Student.objects.all().order_by("last_name", "first_name")
	return render(request, "tracker/student/list.html", {"students": students})


def student_create(request):
	if request.method == "POST":
		form = StudentForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect("student_list")
	else:
		form = StudentForm()

	return render(
		request,
		"tracker/student/form.html",
		{"form": form, "title": "Add Student"},
	)


def student_update(request, student_id):
	student = get_object_or_404(Student, pk=student_id)
	if request.method == "POST":
		form = StudentForm(request.POST, instance=student)
		if form.is_valid():
			form.save()
			return redirect("student_list")
	else:
		form = StudentForm(instance=student)

	return render(
		request,
		"tracker/student/form.html",
		{"form": form, "title": "Edit Student"},
	)


def student_delete(request, student_id):
	student = get_object_or_404(Student, pk=student_id)
	if request.method == "POST":
		student.delete()
		return redirect("student_list")

	return render(
		request,
		"tracker/student/confirm_delete.html",
		{"object": student, "title": "Delete Student"},
	)


def assignment_list(request):
	course_id = request.GET.get("course_id")
	assignments = ProjectAssignment.objects.select_related("student", "course").order_by(
		"deadline"
	)
	if course_id:
		assignments = assignments.filter(course_id=course_id)

	courses = Course.objects.all().order_by("code")
	context = {
		"assignments": assignments,
		"courses": courses,
		"selected_course_id": course_id or "",
		"today": date.today(),
	}
	return render(request, "tracker/assignment/list.html", context)


def assignment_create(request):
	if request.method == "POST":
		form = ProjectAssignmentForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect("assignment_list")
	else:
		form = ProjectAssignmentForm()

	return render(
		request,
		"tracker/assignment/form.html",
		{"form": form, "title": "Add Assignment"},
	)


def assignment_update(request, assignment_id):
	assignment = get_object_or_404(ProjectAssignment, pk=assignment_id)
	if request.method == "POST":
		form = ProjectAssignmentForm(request.POST, instance=assignment)
		if form.is_valid():
			form.save()
			return redirect("assignment_list")
	else:
		form = ProjectAssignmentForm(instance=assignment)

	return render(
		request,
		"tracker/assignment/form.html",
		{"form": form, "title": "Edit Assignment"},
	)


def assignment_delete(request, assignment_id):
	assignment = get_object_or_404(ProjectAssignment, pk=assignment_id)
	if request.method == "POST":
		assignment.delete()
		return redirect("assignment_list")

	return render(
		request,
		"tracker/assignment/confirm_delete.html",
		{"object": assignment, "title": "Delete Assignment"},
	)
