# jobs/models.py
from django.db import models
from django.utils import timezone
from portal.models import User
import uuid


class Job(models.Model):
    hr = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jobs')

    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=100)
    job_type = models.CharField(
        max_length=50,
        choices=[('FT', 'Full Time'), ('PT', 'Part Time'), ('INTERN', 'Internship')]
    )

    posted_at = models.DateTimeField(auto_now_add=True)

    # 🔑 Application time control
    application_start = models.DateTimeField()
    application_end = models.DateTimeField()

    is_active = models.BooleanField(default=True)

    # 🔗 shareable link
    apply_token = models.UUIDField(default=uuid.uuid4, unique=True)

    def is_open(self):
        now = timezone.now()
        return self.is_active and self.application_start <= now <= self.application_end

    def __str__(self):
        return self.title
