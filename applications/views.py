# applications/views.py
from django.views import View
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from jobs.models import Job
from .serializers import ApplicationSerializer
from django.shortcuts import get_object_or_404, render
from applications.models import Application


class ApplyJobAPIView(APIView):
    permission_classes = []  # public

    def get(self, request, token):
        job = get_object_or_404(Job, apply_token=token)

        if not job.is_open():
            return Response(
                {"message": "This job is no longer accepting applications."},
                status=400
            )

        return Response({
            "title": job.title,
            "description": job.description,
            "location": job.location,
            "job_type": job.job_type,
            "apply_before": job.application_end,
        })

    def post(self, request, token):
        job = get_object_or_404(Job, apply_token=token)

        serializer = ApplicationSerializer(
            data=request.data,
            context={'job': job}
        )

        if serializer.is_valid():
            serializer.save(job=job)
            return Response(
                {"message": "Application submitted successfully"},
                status=201
            )

        return Response(serializer.errors, status=400)


class ApplyJobPageView(View):
    def get(self, request, token):
        job = get_object_or_404(Job, apply_token=token)
        return render(request, "applications/apply_job.html", {"job": job})

    def post(self, request, token):
        job = get_object_or_404(Job, apply_token=token)

        if not job.is_open():
            return render(request, "applications/apply_job.html", {
                "job": job,
                "message": "Applications for this job are closed."
            })

        # Create Application object
        resume_file = request.FILES.get("resume")
        application = Application.objects.create(
            job=job,
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            cover_letter=request.POST.get("cover_letter"),
            resume=resume_file
        )

        return render(request, "applications/apply_job.html", {
            "job": job,
            "message": "Application submitted successfully!"
        })
