from django.db import models
from apps.core.models import BaseModel
from apps.projects.models import Project

# Create your models here.

class Board(BaseModel):
    class TypeChoices(models.TextChoices):
        kanban = 'kanban'
        scrum = 'scrum'
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='boards')
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=10, choices=TypeChoices.choices, default=TypeChoices.kanban)
    description = models.TextField(blank=True)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class BoardColumn(BaseModel):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='columns')
    name = models.CharField(max_length=255)
    position = models.PositiveIntegerField()
    color = models.CharField(max_length=100)
    # status = models.ManyToManyField(, related_name='columns_status', blank=True)
    def __str__(self):
        return self.name
    class Meta:
        unique_together = (('board', 'position'),)
