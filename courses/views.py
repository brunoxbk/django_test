from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, \
    CreateView, UpdateView, DeleteView
from students.models import Student
from .models import Course
from .forms import CourseForm

from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .forms import EnrollmentForm


class CourseListView(ListView):
    model = Course
    context_object_name = 'courses'


class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    success_url = reverse_lazy('courses:list')
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        return form


class CourseDetailView(DetailView):
    model = Course
    context_object_name = 'course'


class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    success_url = reverse_lazy('courses:list')


class CourseDeleteView(DeleteView):
    model = Course
    success_url = reverse_lazy('courses:list')


class EnrollmentCreateView(View):
    def get(self, request, student_pk, *args, **kwargs):
        student = get_object_or_404(Student, pk=student_pk)
        form = EnrollmentForm(initial={'student': student.pk})
        return render(request, 'courses/enrollment_form.html', {'form': form})

    def post(self, request, student_pk, *args, **kwargs):
        data = request.POST.copy()
        student = get_object_or_404(Student, pk=student_pk)
        data['student'] = student.pk
        form = EnrollmentForm(data)
        if form.is_valid():
            form.save()
            return redirect('courses:list')
        return render(request, 'courses/enrollment_form.html', {'form': form})