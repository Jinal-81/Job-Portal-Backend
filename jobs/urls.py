from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobViewSet, JobSearchView, SavedJobViewSet

router = DefaultRouter()
router.register(r'jobs', JobViewSet, basename='job')
router.register(r'saved-jobs', SavedJobViewSet, basename='saved-job')

urlpatterns = [
    path('', include(router.urls)),
    path('search/', JobSearchView.as_view(), name='job-search'),
]
