from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User


# Create your models here.

class Dashboard(BaseModel):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="dashboards"
    )

    name = models.CharField(
        max_length=100
    )

    is_default = models.BooleanField(
        default=False
    )
    def __str__(self):
        return self.name
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=('user', 'name'),
                name='unique_dashboard_name_per_user'
            ),
            models.UniqueConstraint(
                fields=["user"],
                condition=models.Q(is_default=True),
                name="unique_default_dashboard_per_user",
            ),
        ]


class Widget(BaseModel):
    class WidgetType(models.TextChoices):
        ASSIGNED_TO_ME = "assigned_to_me", "Assigned to Me"
        RECENT_ACTIVITY = "recent_activity", "Recent Activity"
        SPRINT_BURNDOWN = "sprint_burndown", "Sprint Burndown"
        PIE_CHART = "pie_chart", "Pie Chart"
        CALENDAR = "calendar", "Calendar"
        WORKLOAD = "workload", "Workload"
        STATISTICS = "statistics", "Statistics"

    dashboard = models.ForeignKey(
        Dashboard,
        on_delete=models.CASCADE,
        related_name="widgets"
    )

    type = models.CharField(
        max_length=50,
        choices=WidgetType.choices
    )

    position = models.JSONField(
        default=dict
    )

    settings = models.JSONField(
        default=dict,
        blank=True
    )
    def __str__(self):
        return f'{self.dashboard} - {self.type}'



