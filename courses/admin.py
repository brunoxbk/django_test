from django.contrib import admin
from .models import Course, Enrollment


class EnrrolmentInline(admin.TabularInline):
    model = Enrollment
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)
    inlines = [EnrrolmentInline]
    ordering = ('-created_at',)