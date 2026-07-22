from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

# Create your models here.

class Notification(BaseModel):
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notification_recipient')
    actor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='notification_actor')
    verb = models.CharField(max_length=50, null=True, blank=True)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.UUIDField()
    target = GenericForeignKey('content_type', 'object_id')
    read = models.BooleanField(default=False)

    class Meta:
        db_table = 'notification'
        ordering = ('-created',)
    def __str__(self):
        return self.verb
class NotificationSetting(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_setting')
    email = models.BooleanField(default=True)
    push = models.BooleanField(default=False)
    browser = models.BooleanField(default=False)
    slack = models.BooleanField(default=False)

    class Meta:
        db_table = 'notification_setting'
    def __str__(self):
        return self.user
    