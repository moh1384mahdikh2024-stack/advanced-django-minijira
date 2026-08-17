from django.db import models
from apps.core.models import BaseModel
from apps.issues.models import Issue
from apps.users.models import User

# Create your models here.

class Worklog(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='workـlogs')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workـlogs')
    started_at = models.DateTimeField()
    time_spent = models.DurationField()
    description = models.TextField(blank=True)
    def __str__(self):
        return f'{self.issue} - {self.user}- {self.time_spent}'


