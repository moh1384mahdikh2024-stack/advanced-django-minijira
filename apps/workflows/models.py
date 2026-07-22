from django.db import models
from apps.core.models import BaseModel
from apps.projects.models import Project

# Create your models here.

class Workflow(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    is_default = models.BooleanField(default=False)
    class Meta:
        db_table = 'workflow'
        unique_together = (('project', 'name'),)
        ordering = ('name',)
    def __str__(self):
        return self.name

class Status(BaseModel):
    class Category(models.TextChoices):
        todo = ('Todo','برای انجام')
        in_progress = ('In_progress','در حال انجام')
        done = ('Done','انجام شده')

    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    category = models.CharField(choices=Category.choices, max_length=50)
    color = models.CharField(max_length=100)
    position = models.PositiveIntegerField()

    class Meta:
        db_table = 'status'
        unique_together = (('workflow', 'name'),)
        ordering = ('name',)
    def __str__(self):
        return self.name
class Transition(BaseModel):
    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE)
    from_status = models.ForeignKey(Status, on_delete=models.PROTECT,related_name='transition_from_status')
    to_status = models.ForeignKey(Status, on_delete=models.PROTECT,related_name='transition_to_status')
    name = models.CharField(max_length=100)
    condition = models.JSONField()
    validator = models.JSONField()
    color = models.CharField(max_length=100)
    post_function = models.JSONField()
    class Meta:
        db_table = 'transition'
        unique_together = (('workflow', 'name'),)
        ordering = ('name',)
    def __str__(self):
        return self.name
