from django.contrib import admin
from .models import Worklog

# Register your models here.
@admin.register(Worklog)
class WorklogAdmin(admin.ModelAdmin):
    list_display = ('issue', 'user', 'time_spent')