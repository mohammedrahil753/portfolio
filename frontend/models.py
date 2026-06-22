from django.db import models

class ContactMessage(models.Model):
    objects = models.Manager()
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"


class Skill(models.Model):
    objects = models.Manager()
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100) # e.g. Languages, Backend, Frontend, Databases, Tools, Deployment, Concepts

    def __str__(self):
        return f"{self.name} ({self.category})"


class Experience(models.Model):
    objects = models.Manager()
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    duration = models.CharField(max_length=100) # e.g. Dec 2024 - May 2025
    description = models.TextField() # Separated by newlines for bullet points

    def __str__(self):
        return f"{self.role} at {self.company}"


class Project(models.Model):
    objects = models.Manager()
    title = models.CharField(max_length=150)
    badge = models.CharField(max_length=100) # e.g. Web Application, Personal Portfolio
    description = models.TextField()
    tech_stack = models.CharField(max_length=200) # e.g. Django, Python, SQLite
    highlights = models.TextField(blank=True, null=True) # Separated by newlines for bullet points
    github_link = models.CharField(max_length=250, blank=True, null=True)
    live_link = models.CharField(max_length=250, blank=True, null=True)

    def __str__(self):
        return self.title


class Education(models.Model):
    objects = models.Manager()
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    location = models.CharField(max_length=150, blank=True, null=True)
    duration = models.CharField(max_length=100) # e.g. Nov 2021 - Jun 2025
    details = models.TextField(blank=True, null=True) # e.g. CGPA: 6.43/10

    def __str__(self):
        return f"{self.degree} at {self.institution}"


class Certification(models.Model):
    objects = models.Manager()
    title = models.CharField(max_length=150)
    authority = models.CharField(max_length=150) # e.g. Zoople Technologies

    def __str__(self):
        return f"{self.title} - {self.authority}"


class Award(models.Model):
    objects = models.Manager()
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.title
