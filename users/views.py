from rest_framework import generics, permissions
from .models import User, RecruiterProfile, CandidateProfile
from .serializers import (
    UserRegistrationSerializer, 
    UserSerializer, 
    RecruiterProfileSerializer, 
    CandidateProfileSerializer
)

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]

class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user

class RecruiterProfileUpdateView(generics.RetrieveUpdateAPIView):
    serializer_class = RecruiterProfileSerializer
    
    def get_object(self):
        return self.request.user.recruiter_profile

class CandidateProfileUpdateView(generics.RetrieveUpdateAPIView):
    serializer_class = CandidateProfileSerializer
    
    def get_object(self):
        return self.request.user.candidate_profile
