from django.db import models
from apps.core.models import BaseModel
from apps.projects.models import Project

# Create your models here.

class Labels(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE,related_name='labels')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    color = models.CharField(
        max_length=7,
        default="#6B7280"
    )

    def __str__(self):
        return self.name
    class Meta:
        ordering = ['name']
        constraints = [
            models.UniqueConstraint(
                fields=['project', 'name'],
                name='unique_label_per_project',
            )
        ]