from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from apps.issues.models import Issue

# Create your models here.

class Watcher(BaseModel):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='watchers')
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='watchers')

    class Meta:
        db_table = 'watcher'
        unique_together = (('user','issue'),)
    def __str__(self):
        return f'{self.user} {self.issue}'