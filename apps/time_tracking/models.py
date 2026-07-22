from django.db import models
from apps.core.models import BaseModel
from apps.issues.models import Issue
from apps.users.models import User

# Create your models here.

class Worklog(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='worklog')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='worklog')
    started_at = models.DateTimeField()
    time_spent = models.DurationField()
    description = models.TextField()
    class Meta:
        db_table = 'worklog'
        ordering = ['-started_at']
    def __str__(self):
        return f'{self.issue} - {self.user}- {self.started_at}'
class TimeEstimate(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='time_estimate')
    original = models.DurationField()
    remaining = models.DurationField()
    class Meta:
        db_table = 'time_estimate'
    def __str__(self):
        return f'{self.issue} - {self.original} - {self.remaining}'
    


