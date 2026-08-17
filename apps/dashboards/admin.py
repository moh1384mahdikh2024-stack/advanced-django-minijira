from django.contrib import admin
from .models import Dashboard,Widget

# Register your models here.
@admin.register(Dashboard)
class DashboardAdmin(admin.ModelAdmin):
    list_display = ('name','user','is_default')
@admin.register(Widget)
class WidgetAdmin(admin.ModelAdmin):
    list_display = ('dashboard','type')
