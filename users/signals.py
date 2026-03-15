from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, RecruiterProfile, CandidateProfile

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == 'RECRUITER':
            RecruiterProfile.objects.create(user=instance)
        elif instance.role == 'CANDIDATE':
            CandidateProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'recruiter_profile'):
        instance.recruiter_profile.save()
    if hasattr(instance, 'candidate_profile'):
        instance.candidate_profile.save()
