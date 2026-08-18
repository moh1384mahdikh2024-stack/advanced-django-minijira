from django.db import models
from apps.users.models import User
from apps.core.models import BaseModel
from apps.permissions.models import Role
import uuid
# Create your models here.

class PlanChoices(models.TextChoices):
    free = ('free', 'رایگان')
    pro = ('pro', 'پرو')
    enterprise = ('enterprise', 'شرکتی')


class Organization(BaseModel):
    name = models.CharField(max_length=64)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='organization_owner')
    members = models.ManyToManyField(User, related_name='organization_members', through='Membership')
    # plan = models.CharField(max_length=20, choices=PlanChoices.choices, default=PlanChoices.free)

    class Meta:
        verbose_name = 'سازمان'
        verbose_name_plural = 'سازمان'
        db_table = 'organizations'

    def __str__(self):
        return self.name



class MemberShip(BaseModel):
#     ROLE_CHOICES = [
#         ('admin', 'ادمین'),
#         ('manager', 'مدیر'),
#         ('member','عضو'),
#         ('viewer', 'بیننده'),
#
#     ]
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='members',db_index=True)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE,related_name='memberships',db_index=True)
    role = models.ForeignKey(Role, on_delete=models.PROTECT)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'عضویت'
        verbose_name_plural = 'عضویت'
        db_table = 'memberships'
        unique_together = ('user','organization')

    def __str__(self):
        return self.role


class OrganizationInvitation(BaseModel):
    class InvitationStatus(models.TextChoices):
        PENDING = 'pending','Pending'
        ACCEPTED = 'accepted','Accepted'
        REJECTED = 'rejected','Rejected'
        EXPIRED = 'expired','Expired'
        CANCELED = 'canceled','Canceled'
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='organization_invitations')
    email = models.EmailField()
    invited_by = models.ForeignKey(User, on_delete=models.SET_NULL,null=True,blank=True, related_name='organization_invited_by')
    token = models.UUIDField(default=uuid.uuid4, editable=False)
    expires_at = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=InvitationStatus.choices, default=InvitationStatus.PENDING)
    accepted_at = models.DateTimeField(blank=True, null=True)
    class Meta:
        db_table = 'organization_invitations'

    def __str__(self):
        return self.email