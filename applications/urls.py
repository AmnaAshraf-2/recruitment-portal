from django.urls import path
from .views import ApplyJobAPIView, ApplyJobPageView

urlpatterns = [
    path('apply/<uuid:token>/', ApplyJobAPIView.as_view(), name='apply_job_api'),
    path('apply-page/<uuid:token>/', ApplyJobPageView.as_view(), name='apply_job_page'),
]
