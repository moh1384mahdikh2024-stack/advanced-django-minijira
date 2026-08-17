from django.contrib import admin
from .models import Status,WorkflowStatus,Workflow,Transition
# Register your models here.
admin.site.register(Workflow)
@admin.register(WorkflowStatus)
class WorkflowStatusAdmin(admin.ModelAdmin):
    list_display = ('workflow','status')
@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('name','category')
@admin.register(Transition)
class TransitionAdmin(admin.ModelAdmin):
    list_display = ('name','from_status', 'to_status','workflow')
