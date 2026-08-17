from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from apps.issues.models import Issue


# Create your models here.

class Activity(BaseModel):
    class ActivityAction(models.TextChoices):
        CREATE = "create", 'Create'
        UPDATE = "update", 'Update'
        DELETE = "delete", 'Delete'
        COMMENT = "comment", 'Comment'
        ATTACHMENT = "attachment", 'Attachment'
        WATCHER_ADD = "watcher_add", 'Watcher Add'
        WATCHER_REMOVE = "watcher_remove", 'Watcher Remove'
        REACTION = "reaction", 'Reaction'
        MENTION = "mention", 'Mention'

    actor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='activities')
    action = models.CharField(choices=ActivityAction.choices, max_length=50, db_index=True)
    field = models.CharField(max_length=50, blank=True)
    old_value = models.JSONField(null=True, blank=True)
    new_value = models.JSONField(null=True, blank=True)
    ip = models.GenericIPAddressField()
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = 'activities'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.actor} {self.action} {self.issue}'
