from django import forms
from .models import Course, Enrollment
from students.models import Student


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description']


class EnrollmentForm(forms.ModelForm):
    student = forms.ModelChoiceField(
        queryset=Student.objects.all(),
        widget=forms.Select(attrs={'disabled': 'true'}))

    class Meta:
        model = Enrollment
        fields = ['student', 'course']
