from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User


# Create your models here.

class Permission(BaseModel):
    class Category(models.TextChoices):
        ISSUE = 'issue', 'Issue'
        COMMENT = 'comment', 'Comment'
        PROJECT = 'project', 'Project'
        WORKFLOW = 'workflow', 'Workflow'
        BOARD = 'board', 'Board'

    code = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=10, choices=Category.choices)
    is_system = models.BooleanField(default=False)

    class Meta:
        db_table = 'permission'
        unique_together = (('code', 'name'),)

    def __str__(self):
        return self.name


class Role(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_system = models.BooleanField(default=False)
    permissions = models.ManyToManyField(Permission, related_name='roles', through='PermissionRole')

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'role'


class PermissionRole(BaseModel):
    role = models.ForeignKey(Role, related_name='permissionsRole', on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, related_name='permissionsRole', on_delete=models.CASCADE)

    class Meta:
        db_table = 'permission_role'
        unique_together = (('role', 'permission'),)

    def __str__(self):
        return self.role.name
