from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User

# Create your models here.

class SavedFilter(BaseModel):
    name = models.CharField(max_length=100)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="saved_filters"
    )

    query = models.TextField()

    description = models.TextField(
        blank=True
    )

    is_favourite = models.BooleanField(
        default=False
    )
    def __str__(self):
        return self.name
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["owner", "query"],
                name="unique_saved_filter_owner_query"
            )
        ]