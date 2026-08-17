from django.contrib import admin
from .models import Board,BoardColumn,BoardColumnStatus

# Register your models here.
admin.site.register(Board)
admin.site.register(BoardColumn)
@admin.register(BoardColumnStatus)
class BoardColumnStatusAdmin(admin.ModelAdmin):
    list_display = ('column','status')