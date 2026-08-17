from django.db import models
from apps.core.models import BaseModel
from apps.projects.models import Project
from apps.workflows.models import Status

# Create your models here.

class Board(BaseModel):
    class BoardType(models.TextChoices):
        KANBAN = 'kanban','Kanban'
        SCRUM = 'scrum', 'Scrum'
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='boards')
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=10, choices=BoardType.choices)
    description = models.TextField(blank=True)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class BoardColumn(BaseModel):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='columns')
    name = models.CharField(max_length=255)
    position = models.PositiveIntegerField()
    color = models.CharField(max_length=100)
    status = models.ManyToManyField(Status, related_name='board_columns', blank=True,through='BoardColumnStatus')
    def __str__(self):
        return self.name
    class Meta:
        unique_together = (('board', 'position'),)

class BoardColumnStatus(BaseModel):
    column = models.ForeignKey(BoardColumn, on_delete=models.CASCADE, related_name='column_statuses')
    status = models.ForeignKey(Status, on_delete=models.CASCADE,related_name='column_statuses')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['column', 'status'], name='unique_column_status')
        ]
    def __str__(self):
        return f'{self.column} | {self.status}'
