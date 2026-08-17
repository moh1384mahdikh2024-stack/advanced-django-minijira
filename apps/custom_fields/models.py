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
    type = models.CharField(choices=FieldTypes.choices,max_length=50)
    description = models.TextField(blank=True)
    required = models.BooleanField(default=False)
    default_value = models.JSONField(
        null=True,
        blank=True,
    )
    configuration = models.JSONField(
        null=True,
        blank=True,
    )
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["project", "name"],
                name="unique_custom_field_name_per_project",
            )
        ]
    def __str__(self):
        return self.name

class CustomFieldOption(BaseModel):
    field = models.ForeignKey(
        CustomField,
        on_delete=models.CASCADE,
        related_name="options"
    )

    value = models.CharField(
        max_length=100
    )

    position = models.PositiveSmallIntegerField(
        default=0
    )
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["field", "value"],
                name="unique_custom_field_option"
            ),
            models.UniqueConstraint(
                fields=["field", "position"],
                name="unique_custom_field_option_position"
            )
        ]
    def __str__(self):
        return f'{self.field} | {self.value}'


class CustomFieldValue(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='custom_field_values')
    field = models.ForeignKey(CustomField, on_delete=models.CASCADE,related_name='custom_field_values')
    value = models.JSONField(
        null=True,
        blank=True,
    )
    class Meta:
            constraints = [
                models.UniqueConstraint(
                    fields=["issue", "field"],
                    name="unique_custom_field_value_per_issue"
                )
            ]
    def __str__(self):
        return f'{self.issue} {self.field}'
