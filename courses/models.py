from django.db import models
from students.models import Student


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    students = models.ManyToManyField(Student, through='Enrollment')

    def __str__(self):
        return self.title


class Enrollment(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    course = models.ForeignKey('courses.Course', on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)
    is_free = models.BooleanField(default=False)

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student} enrolled in {self.course}"
    
    def save(self, *args, **kwargs):

        if self.student.first_name[0].lower() == 'a':
            self.is_free = True

        super().save(*args, **kwargs)
