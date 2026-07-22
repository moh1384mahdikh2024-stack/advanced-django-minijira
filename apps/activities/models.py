from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from apps.issues.models import Issue

# Create your models here.

class Activity(BaseModel):
    class ActivityAction(models.TextChoices):
        CREATED = "created", "Created"
        UPDATED = "updated", "Updated"
        STATUS_CHANGED = "status_changed", "Status Changed"
        PRIORITY_CHANGED = "priority_changed", "Priority Changed"
        ASSIGNEE_CHANGED = "assignee_changed", "Assignee Changed"
        COMMENT_ADDED = "comment_added", "Comment Added"
        ATTACHMENT_UPLOADED = "attachment_uploaded", "Attachment Uploaded"
        SPRINT_CHANGED = "sprint_changed", "Sprint Changed"
        LABEL_ADDED = "label_added", "Label Added"
        WATCHER_ADDED = "watcher_added", "Watcher Added"
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='activities')
    action = models.CharField(choices=ActivityAction.choices, default=ActivityAction.CREATED, max_length=50,db_index=True)
    old_value = models.JSONField()
    new_value = models.JSONField()
    ip = models.GenericIPAddressField()
    metadata = models.JSONField()

    class Meta:
        db_table = 'activities'
        ordering = ['-created_at']
    def __str__(self):
        return self.action
    

