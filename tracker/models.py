from django.db import models


class Course(models.Model):
	name = models.CharField(max_length=200)
	code = models.CharField(max_length=50, unique=True)

	def __str__(self) -> str:
		return f"{self.code} - {self.name}"


class Student(models.Model):
	first_name = models.CharField(max_length=100)
	last_name = models.CharField(max_length=100)
	student_number = models.CharField(max_length=50, unique=True)

	def __str__(self) -> str:
		return f"{self.student_number} - {self.first_name} {self.last_name}"


class ProjectAssignment(models.Model):
	student = models.ForeignKey(Student, on_delete=models.CASCADE)
	course = models.ForeignKey(Course, on_delete=models.CASCADE)
	topic = models.CharField(max_length=200)
	deadline = models.DateField()
	is_submitted = models.BooleanField(default=False)

	def __str__(self) -> str:
		return f"{self.student} - {self.course} - {self.topic}"
