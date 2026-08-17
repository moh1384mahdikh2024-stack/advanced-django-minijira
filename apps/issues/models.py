from django.core.exceptions import ValidationError
from django.db import models

from apps.core.models import BaseModel
from apps.projects.models import Project, ProjectComponent, ProjectVersion
from apps.sprints.models import Sprint
from apps.workflows.models import Status
from apps.users.models import User
from apps.labels.models import Labels


# Create your models here.

class Issue(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='issues')
    issue_number = models.PositiveIntegerField(editable=False)
    issue_type = models.ForeignKey('IssueType', on_delete=models.PROTECT, related_name='issues')
    key = models.CharField(max_length=50, db_index=True,editable=False)
    summary = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    reporter = models.ForeignKey(User, on_delete=models.PROTECT, related_name='reported_issues')
    assignee = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='issues_assignee', null=True, blank=True)
    priority = models.ForeignKey('Priority', on_delete=models.PROTECT, related_name='issues_priority')
    status = models.ForeignKey(Status, on_delete=models.PROTECT, related_name='issues')
    resolution = models.ForeignKey('Resolution', on_delete=models.SET_NULL, related_name='issues', null=True,
                                   blank=True)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, related_name='subtasks', null=True, blank=True)
    epic = models.ForeignKey('self', on_delete=models.SET_NULL, related_name='stories', null=True, blank=True)
    sprint = models.ForeignKey(Sprint, on_delete=models.SET_NULL, related_name='issues', null=True, blank=True)
    component = models.ForeignKey(ProjectComponent, on_delete=models.SET_NULL, related_name='issues',
                                  null=True, blank=True)
    version = models.ForeignKey(ProjectVersion, on_delete=models.SET_NULL, related_name='issues', null=True,blank=True)
    remaining_estimate = models.DurationField(
        blank=True,
        null=True
    )
    estimated = models.DurationField(blank=True, null=True)
    story_points = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    start_date = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    resolution_date = models.DateTimeField(null=True, blank=True)
    environment = models.TextField(blank=True)
    security_level = models.CharField(max_length=100, blank=True)
    labels = models.ManyToManyField(
        Labels,
        blank=True,
        related_name="issues"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["project", "issue_number"],
                name="unique_issue_number_per_project",
            ),
        ]
        ordering = ['-created_at']

    def __str__(self):
        return self.key


class IssueType(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    is_subtask = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Priority(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    level = models.PositiveSmallIntegerField()
    color = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_default = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['level']


class Resolution(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# class SecurityLevel(BaseModel):
#     project = models.ForeignKey(Project, on_delete=models.CASCADE,related_name='security_levels')
#     name = models.CharField(max_length=100)
#     description = models.TextField()
#
#     def __str__(self):
#         return self.name


class IssueLinkType(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    outward_name = models.CharField(max_length=100)
    inward_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class IssueRelation(BaseModel):
    source_issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='outgoing_relations')
    target_issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='incoming_relations')
    link_type = models.ForeignKey(IssueLinkType, on_delete=models.PROTECT, related_name='relations')
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_issue_relations', )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "source_issue",
                    "target_issue",
                    "link_type",
                ],
                name="unique_issue_relation",
            )
        ]

    def __str__(self):
        return (
            f"{self.source_issue.key} "
            f"{self.link_type.outward_name} "
            f"{self.target_issue.key}"
        )

    def clean(self):
        if self.source_issue == self.target_issue:
            raise ValidationError('An issue cannot be linked to itself.')



class IssueWatcher(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='watched_issues')
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL,null=True, related_name='added_watchers')

    class Meta:
        unique_together = (('issue', 'user'),)
    def __str__(self):
        return (
            f"{self.issue.key} "
        )

