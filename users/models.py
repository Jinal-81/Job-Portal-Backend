from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('RECRUITER', 'Recruiter'),
        ('CANDIDATE', 'Candidate'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CANDIDATE')

    def __str__(self):
        return f"{self.username} - {self.role}"

class RecruiterProfile(models.fields.related.RelatedField):
    pass # Wait, I shouldn't use RelatedField like this, I will just use models.Model

class RecruiterProfileModel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='recruiter_profile')
    company_name = models.CharField(max_length=255)
    company_website = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.company_name}"

class CandidateProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='candidate_profile')
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    skills = models.TextField(help_text="Comma separated skills", blank=True)

    def __str__(self):
        return f"{self.user.username} - Candidate"

# Fix the class name
RecruiterProfile = RecruiterProfileModel
