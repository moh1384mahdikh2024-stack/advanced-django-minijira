from django.contrib import admin
from .models import Issue,IssueType,IssueLinkType,IssueWatcher,IssueRelation,Priority,Resolution

# Register your models here.
@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('summary','key','project','reporter','priority','status')
admin.site.register(IssueLinkType)
admin.site.register(IssueWatcher)
admin.site.register(IssueRelation)
admin.site.register(Resolution)
admin.site.register(Priority)