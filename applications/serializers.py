from rest_framework import serializers
from .models import Application
from jobs.serializers import JobSerializer

class ApplicationSerializer(serializers.ModelSerializer):
    job_detail = JobSerializer(source='job', read_only=True)
    candidate_name = serializers.ReadOnlyField(source='candidate.username')

    class Meta:
        model = Application
        fields = '__all__'
        read_only_fields = ['candidate', 'status', 'applied_at', 'updated_at']
