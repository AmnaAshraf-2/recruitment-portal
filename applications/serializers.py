# applications/serializers.py
from rest_framework import serializers
from .models import Application
from django.utils import timezone

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = '__all__'
        read_only_fields = ('job', 'status')

    def validate(self, data):
        job = self.context['job']
        if not job.is_open():
            raise serializers.ValidationError("Applications for this job are closed.")
        return data
