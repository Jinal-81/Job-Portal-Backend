from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    RegisterView, 
    ProfileView, 
    RecruiterProfileUpdateView, 
    CandidateProfileUpdateView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/recruiter/', RecruiterProfileUpdateView.as_view(), name='recruiter_profile_update'),
    path('profile/candidate/', CandidateProfileUpdateView.as_view(), name='candidate_profile_update'),
]
