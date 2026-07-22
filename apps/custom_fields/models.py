from django.db import models
from apps.core.models import BaseModel
from apps.projects.models import Project
from apps.issues.models import Issue


# Create your models here.

class CustomField(BaseModel):
    class FieldTypes(models.TextChoices):
        TEXT = 'text','Text'
        TEXTAREA = 'textarea','Textarea'
        NUMBER = 'number','Number'
        DATE = 'date','Date'
        DATETIME = 'datetime','DateTime'
        BOOLEAN = 'boolean','Boolean'
        SELECT = 'select','Select'
        MULTI_SELECT = 'multi_select','Multi select'
        USER = 'user','User'
        URL = 'url','URL'
        EMAIL = 'email','Email'
    project = models.ForeignKey(Project, on_delete=models.CASCADE,related_name='custom_fields')
    name = models.CharField(max_length=255)
    type = CharField(choices=FieldTypes.choices,max_length=50)
    required = models.BooleanField(default=False)
    default = models.JSONField(
        null=True,
        blank=True,
    )
    configuration = models.JSONField(
        null=True,
        blank=True,
    )
    class Meta:
        db_table = 'custom_field'
    def __str__(self):
        return self.name

class CustomFieldValue(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='custom_field_values')
    field = models.ForeignKey(CustomField, on_delete=models.CASCADE,related_name='custom_field_values')
    value = models.JSONField(
        null=True,
        blank=True,
    )
    class Meta:
        db_table = 'custom_field_value'
        unique_together = (('issue', 'field'),)
    def __str__(self):
        return f'{self.issue} {self.field}'
