from django.conf import settings
from django.db import models
from events.models import Event

class Registration(models.Model):

    class Status(models.TextChoices):
        REGISTERED = "REGISTERED", "Registered"
        CANCELLED = "CANCELLED", "Cancelled"
        ATTENDED = "ATTENDED", "Attended"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.REGISTERED
    )

    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "event")

    def __str__(self):
        return f"{self.user.username} - {self.event.title}"


class Attendance(models.Model):

    registration = models.OneToOneField(
        Registration,
        on_delete=models.CASCADE
    )

    checked_in = models.BooleanField(default=False)

    checked_in_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.registration.user.username