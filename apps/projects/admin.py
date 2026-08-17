from django.contrib import admin
from .models import Project,ProjectMember,ProjectVersion,ProjectComponent
# Register your models here.

admin.site.register(Project)
@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    list_display = ['user','project']
@admin.register(ProjectVersion)
class ProjectVersionAdmin(admin.ModelAdmin):
    list_display = ['project','name']
@admin.register(ProjectComponent)
class ProjectComponentAdmin(admin.ModelAdmin):
    list_display = ['project','name','lead']