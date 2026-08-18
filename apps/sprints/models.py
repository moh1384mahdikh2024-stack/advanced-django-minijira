from django.db import models
from django.db.models import Q

from apps.core.models import BaseModel,AuditModel
from apps.boards.models import Board
from apps.users.models import User


# Create your models here.

class Sprint(BaseModel, AuditModel):
    class State(models.TextChoices):
        FUTURE = 'future', 'Future'
        ACTIVE = 'active', 'Active'
        COMPLETED = 'completed', 'Completed'
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='sprints')
    name = models.CharField(max_length=255)
    goal = models.TextField(blank=True)
    state = models.CharField(max_length=20, choices=State.choices, default=State.FUTURE)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    completed_at = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'sprints'
        ordering = ['-start_date']
        constraints = [
            models.UniqueConstraint(
                fields=['board',],
                condition=Q(state = 'active'),
                name='unique_active_sprint_per_board',
            )
        ]
    def __str__(self):
        return self.name
    




