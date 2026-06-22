from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    objects = models.Manager()
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    title = models.CharField(max_length=150, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    location = models.CharField(max_length=150, blank=True, null=True)
    linkedin_url = models.CharField(max_length=250, blank=True, null=True)
    github_url = models.CharField(max_length=250, blank=True, null=True)
    whatsapp_url = models.CharField(max_length=250, blank=True, null=True)
    instagram_url = models.CharField(max_length=250, blank=True, null=True)
    facebook_url = models.CharField(max_length=250, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
