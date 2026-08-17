from django.contrib import admin
from .models import CustomField,CustomFieldOption,CustomFieldValue

# Register your models here.

@admin.register(CustomField)
class CustomFieldAdmin(admin.ModelAdmin):
    list_display = ('name','project','type')
@admin.register(CustomFieldOption)
class CustomFieldOptionAdmin(admin.ModelAdmin):
    list_display = ('field','value','position')
@admin.register(CustomFieldValue)
class CustomFieldValueAdmin(admin.ModelAdmin):
    list_display = ('field','value','issue')