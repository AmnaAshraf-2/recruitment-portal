from django.contrib import admin
from .models import Application
# Register your models here.
# applications/admin.py
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('job', 'full_name', 'email', 'status')
