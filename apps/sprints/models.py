from django.db import models
from apps.core.models import BaseModel
from apps.boards.models import Board
from apps.users.models import User


# Create your models here.

class Sprint(BaseModel):
    class SprintState(models.TextChoices):
        FUTURE = 'F', 'Future'
        ACTIVE = 'A', 'Active'
        COMPLETED = 'C', 'Completed'
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='sprints')
    name = models.CharField(max_length=255)
    goal = models.TextField(blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    state = models.CharField(max_length=1, choices=SprintState.choices, default=SprintState.FUTURE)
    class Meta:
        db_table = 'sprints'
        ordering = ['-start_date']
    def __str__(self):
        return self.name
    




