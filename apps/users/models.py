from django.db import models
from django.contrib.auth.models import AbstractUser

from apps.core.models import BaseModel,TimeStampedModel


# Create your models here.


class User(AbstractUser, BaseModel):
    email = models.EmailField(unique=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    timezone = models.CharField(max_length=20, null=True, blank=True)
    is_email_varified = models.BooleanField(default=False)
    last_seen_at = models.DateTimeField(null=True, blank=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربر'
        db_table = 'users'

    def __str__(self):
        return self.username


class Profile(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    job_title = models.CharField(max_length=100, blank=True)
    department = models.CharField(max_length=100, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    website = models.URLField(blank=True)
    preferences = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return self.user.username

