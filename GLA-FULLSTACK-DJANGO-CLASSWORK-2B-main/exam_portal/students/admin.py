from django.contrib import admin
from .models import ExamForm


@admin.register(ExamForm)
class ExamFormAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'year', 'phone_number', 'student', 'submitted_at')
    list_filter = ('year', 'course')
    search_fields = ('full_name', 'course', 'phone_number')
    ordering = ('-submitted_at',)
    readonly_fields = ('submitted_at',)
