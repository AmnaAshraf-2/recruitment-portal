# jobs/urls.py
from django.urls import path, include
from .views import JobViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('jobs', JobViewSet, basename='jobs')

urlpatterns = [
    path('', include(router.urls)),
]
