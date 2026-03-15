from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Application

@shared_task
def send_application_email(application_id):
    try:
        application = Application.objects.select_related('candidate', 'job__posted_by').get(id=application_id)
        
        # Email to candidate
        send_mail(
            subject=f"Application Received: {application.job.title}",
            message=f"Hi {application.candidate.first_name},\n\nYour application for {application.job.title} has been successfully received.\n\nThank you!",
            from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@jobportal.com',
            recipient_list=[application.candidate.email],
            fail_silently=False,
        )

        # Email to recruiter
        send_mail(
            subject=f"New Application for {application.job.title}",
            message=f"Hi {application.job.posted_by.first_name},\n\nYou have received a new application from {application.candidate.username} for the job {application.job.title}.\n\nLog in to review.",
            from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@jobportal.com',
            recipient_list=[application.job.posted_by.email],
            fail_silently=False,
        )
        return "Emails sent successfully"
    except Application.DoesNotExist:
        return "Application not found"
