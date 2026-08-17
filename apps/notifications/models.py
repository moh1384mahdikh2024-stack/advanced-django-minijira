from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from apps.issues.models import Issue


# Create your models here.

class Notification(BaseModel):
    class NotificationTypeChoices(models.TextChoices):
        ASSIGNED = "assigned"
        COMMENT = "comment"
        MENTION = "mention"
        STATUS_CHANGED = "status_changed"
        ATTACHMENT = "attachment"
        WATCHER = "watcher"
        REACTION = "reaction"
        DUE_DATE = "due_date"

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    actor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='+')
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, null=True, blank=True, related_name='notifications')
    notification_type = models.CharField(max_length=50, choices=NotificationTypeChoices.choices)
    title = models.CharField(max_length=255)
    body = models.TextField()
    is_read = models.BooleanField(default=False)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = 'notification'
        ordering = ('-created_at',)

    def __str__(self):
        return self.title


class NotificationDelivery(BaseModel):

    class DeliveryStatusChoices(models.TextChoices):
        PENDING = "pending", "Pending"
        SENT = "sent", "Sent"
        FAILED = "failed", "Failed"

    notification = models.ForeignKey(Notification, on_delete=models.CASCADE, related_name="deliveries")
    status = models.CharField(max_length=20, choices=DeliveryStatusChoices.choices)
    sent_at = models.DateTimeField(null=True, blank=True)
    failed_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(blank=True)

    def __str__(self):
        return self.notification

