from django.db import models
from apps.core.models import BaseModel
from apps.projects.models import Project

# Create your models here.

class Workflow(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_default = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    class Meta:
        db_table = 'workflow'
        ordering = ('name',)
    def __str__(self):
        return self.name

class Status(BaseModel):
    class Category(models.TextChoices):
        TODO = 'todo','Todo'
        IN_PROGRESS = 'in_progress','In Progress'
        DONE = 'done','Done'

    name = models.CharField(max_length=50)
    category = models.CharField(choices=Category.choices, max_length=50,default=Category.TODO)
    color = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'status'
        ordering = ('name',)
    def __str__(self):
        return self.name


class WorkflowStatus(BaseModel):
    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE,related_name="workflow_statuses")
    status = models.ForeignKey(Status, on_delete=models.CASCADE,related_name="workflow_statuses")
    order = models.PositiveSmallIntegerField()
    is_initial = models.BooleanField(default=False)
    is_final = models.BooleanField(default=False)
    class Meta:
        db_table = 'workflow_status'
        unique_together = (('workflow', 'status'),)
        ordering = ('order',)
    def __str__(self):
        return f'{self.workflow} - {self.status}'



class Transition(BaseModel):
    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE,related_name='transitions')
    from_status = models.ForeignKey(Status, on_delete=models.CASCADE,related_name='outgoing_transitions')
    to_status = models.ForeignKey(Status, on_delete=models.CASCADE,related_name='incoming_transitions')
    name = models.CharField(max_length=100)
    class Meta:
        db_table = 'transition'
        unique_together = (('workflow', 'from_status', 'to_status'),)
    def __str__(self):
        return self.name
