from django.contrib import admin
from .models import Permission,PermissionRole,Role
# Register your models here.
@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ['code','name','category']
admin.site.register(Role)
@admin.register(PermissionRole)
class PermissionRoleAdmin(admin.ModelAdmin):
    list_display = ['permission','role']
