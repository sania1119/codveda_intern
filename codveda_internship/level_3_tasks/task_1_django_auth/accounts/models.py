from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    """
    Profile extension linking to Django's standard User model.
    Adds roles, verification tags, and descriptive fields.
    """

    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('editor', 'Editor'),
        ('viewer', 'Viewer'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='viewer')
    bio = models.TextField(max_length=500, blank=True)
    email_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user.username}'s Profile ({self.get_role_display()})"
