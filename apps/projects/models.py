from django.db import models
from django.db.models import UniqueConstraint

from apps.users.models import User
from apps.organizations.models import Organization
from apps.core.models import BaseModel, AuditModel
from apps.workflows.models import Workflow


class Project(BaseModel, AuditModel):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='projects')
    lead = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='project_owner')
    members = models.ManyToManyField(User, blank=True, through='ProjectMember')
    # status = models.CharField(max_length=200, choices=Status_Choices.choices, default=Status_Choices.PLANNING)
    # deadline = models.DateTimeField(null=True, blank=True)
    is_private = models.BooleanField(default=False)
    key = models.CharField(max_length=50)
    is_archived = models.BooleanField(default=False)
    default_assignee = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                                         related_name='default_assignee')
    workflow = models.ForeignKey(Workflow, on_delete=models.PROTECT, related_name='projects')
    next_issue_number = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = 'پروژه'
        verbose_name_plural = 'پروژه'
        constraints = [
            UniqueConstraint(fields=['organization', 'key'], name='unique_project_key'),
            UniqueConstraint(fields=['organization', 'name'], name='unique_project_name'),
        ]

    def __str__(self):
        return self.name


class ProjectMember(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='project_members')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='project_members', null=True)
    # role = models.CharField(choices=ProjectRole.choices, default=ProjectRole.project_admin, max_length=50)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = (('project', 'user'),)

    def __str__(self):
        return self.role


class ProjectComponent(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='project_components')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    lead = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='project_components', null=True)

    class Meta:
        unique_together = (('project', 'name'),)

    def __str__(self):
        return self.name


class ProjectVersion(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='project_versions')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    release_date = models.DateTimeField(null=True, blank=True)
    is_released = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)

    class Meta:
        unique_together = (('project', 'name'),)

    def __str__(self):
        return f'{self.project} : {self.name}'
