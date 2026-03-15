from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Application
from .serializers import ApplicationSerializer
from .tasks import send_application_email

class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'RECRUITER':
            return Application.objects.filter(job__posted_by=user)
        return Application.objects.filter(candidate=user)

    def perform_create(self, serializer):
        application = serializer.save(candidate=self.request.user)
        # Dispatch celery task
        send_application_email.delay(application.id)

    def update(self, request, *args, **kwargs):
        # Only recruiters can update application status
        if request.user.role != 'RECRUITER':
            return Response({"detail": "Only recruiters can update status."}, status=status.HTTP_403_FORBIDDEN)
        
        # We only want to update the status here ideally, but standard update is fine for now
        # Restricting standard update to only 'status' could be done via custom serializer
        return super().update(request, *args, **kwargs)
