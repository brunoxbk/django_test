from django.shortcuts import render
from django.views import View
from students.models import Student
from courses.models import Course


class HomeView(View):
    def get(self, request):
        context = {
            'students': Student.objects.all(),
            'courses': Course.objects.all(),
        }
        return render(request, 'core/home.html', context)