from django.db import models

from apps.core.models import BaseModel
from apps.projects.models import Project, ProjectComponent, ProjectVersion
from apps.sprints.models import Sprint
from apps.workflows.models import Status, Workflow
from apps.users.models import User


# Create your models here.

class Issue(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE,related_name='issues')
    issue_type = models.ForeignKey('IssueType', on_delete=models.SET_NULL,related_name='issue_type', null=True)
    key = models.CharField(max_length=50)
    summary = models.TextField()
    description = models.TextField()
    reporter = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='issues_reporter', null=True)
    assignee = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='issues_assignee', null=True)
    priority = models.ForeignKey('Priority', on_delete=models.SET_NULL,related_name='issues_priority', null=True)
    status = models.ForeignKey(Status, on_delete=models.SET_NULL,related_name='issues_status', null=True)
    workflow = models.ForeignKey(Workflow, on_delete=models.SET_NULL,related_name='issues_workflow', null=True)
    sprint = models.ForeignKey(Sprint,on_delete=models.SET_NULL,related_name='issues_sprint', null=True)
    epic = models.ForeignKey('self', on_delete=models.SET_NULL,related_name='issues_epic', null=True)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL,related_name='issues_parent', null=True)
    component = models.ForeignKey(ProjectComponent, on_delete=models.SET_NULL,related_name='issues_component', null=True)
    version = models.ForeignKey(ProjectVersion, on_delete=models.SET_NULL,related_name='issues_version', null=True)
    # estimated = models.DurationField()
    story_points = models.DecimalField(max_digits=5, decimal_places=2)
    start_date = models.DateField(null=True,blank=True)
    due_date = models.DateField(null=True,blank=True)
    resolution = models.ForeignKey('Resolution', on_delete=models.SET_NULL,related_name='issues_resolution', null=True)
    resolution_date = models.DateField(null=True,blank=True)
    environment = models.TextField(blank=True, null=True)




class IssueType(BaseModel):
    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    is_subtask = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Priority(BaseModel):
    name = models.CharField(max_length=50)
    level = models.PositiveSmallIntegerField()
    color = models.CharField(max_length=100)
    icon = models.CharField(max_length=100)
    is_default = models.BooleanField(default=False)
    def __str__(self):
        return self.name

class Resolution(BaseModel):
    name = models.CharField(max_length=50)
    description = models.TextField()
    is_done = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class SecurityLevel(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE,related_name='security_levels')
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
