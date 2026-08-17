from django.contrib import admin
from .models import Sprint

# Register your models here.
@admin.register(Sprint)
class SprintAdmin(admin.ModelAdmin):
    list_display = ('board', 'name', 'state')
