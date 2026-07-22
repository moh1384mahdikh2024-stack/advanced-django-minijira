from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User

# Create your models here.

class Role(BaseModel):
    name = models.CharField(max_length=100,unique=True)
    description = models.TextField(blank=True)
    is_system = models.BooleanField(default=False)
    def __str__(self):
        return self.name
    class Meta:
        db_table = 'role'

class Permission(BaseModel):
    code = models.CharField(max_length=100,unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100)
    permissions = models.ManyToManyField(Role, related_name='permissions',through='PermissionRole')

    class Meta:
        db_table = 'permission'
        unique_together = (('code', 'name'),)
    def __str__(self):
        return self.name
class PermissionRole(BaseModel):
    role = models.ForeignKey(Role, related_name='permissions',on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, related_name='permissions',on_delete=models.CASCADE)
    class Meta:
        db_table = 'permission_role'
        unique_together = (('role', 'permission'),)
    def __str__(self):
        return self.role.name

