from django.contrib import admin
from .models import Job
# Register your models here.
# jobs/admin.py
@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'hr', 'application_end', 'is_active')
