from rest_framework import viewsets, permissions, status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from elasticsearch_dsl import Q

from .models import Job, SavedJob
from .serializers import JobSerializer, SavedJobSerializer
from .documents import JobDocument

class IsRecruiter(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'RECRUITER')

class IsCandidate(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'CANDIDATE')

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsRecruiter]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)

class JobSearchView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        query = request.GET.get('q', '')
        location = request.GET.get('location', '')
        min_salary = request.GET.get('min_salary')

        search = JobDocument.search()

        if query:
            search = search.query("multi_match", query=query, fields=['title', 'description'])
        if location:
            search = search.filter("match", location=location)
        if min_salary:
            search = search.filter("range", salary={'gte': min_salary})

        responses = search.execute()
        
        # Serialize the elasticsearch results back to standard dicts
        results = []
        for hit in responses:
             results.append({
                 'id': hit.meta.id,
                 'title': hit.title,
                 'description': hit.description,
                 'location': hit.location,
                 'salary': hit.salary,
                 'created_at': hit.created_at,
             })

        return Response(results, status=status.HTTP_200_OK)

class SavedJobViewSet(viewsets.ModelViewSet):
    serializer_class = SavedJobSerializer
    permission_classes = [IsCandidate]

    def get_queryset(self):
        return SavedJob.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
