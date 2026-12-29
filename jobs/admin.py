from django.contrib import admin
from .models import Job, JobOpportunity, ApplicationAttempt

admin.site.register(Job)
admin.site.register(JobOpportunity)
admin.site.register(ApplicationAttempt)