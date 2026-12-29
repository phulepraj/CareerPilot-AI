from django.db import models
from django.conf import settings

class Job(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    company_name = models.CharField(max_length=100)
    job_role = models.CharField(max_length=100)
    salary = models.IntegerField()
    location = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    applied_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.company_name
    
class JobOpportunity(models.Model):
    company_name = models.CharField(max_length=100)
    job_role = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    salary = models.CharField(max_length=100, blank=True)
    job_description = models.TextField(blank=True)
    apply_url = models.URLField()
    source = models.CharField(max_length=100)
    posted_date = models.DateField(null=True, blank=True)
    fetched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} - {self.job_role}"
    
class ApplicationAttempt(models.Model):

    STATUS_CHOICES = [
        ('Attempted', 'Attempted'),
        ('Applied', 'Applied'),
        ('Not Applied', 'Not Applied'),
        ('Interview', 'Interview'),
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        JobOpportunity,
        on_delete=models.CASCADE
    )

    first_attempted_at = models.DateTimeField(auto_now_add=True)
    last_attempted_at = models.DateTimeField(auto_now=True)

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='Attempted'
    )

    class Meta:
        unique_together = ('user', 'job')

    def __str__(self):
        return f"{self.user.username} - {self.job.job_role}"
    
class JobSearchPreference(models.Model):

    CITY_CHOICES = [
        ('Pune', 'Pune'),
        ('Mumbai', 'Mumbai'),
        ('Bengaluru', 'Bengaluru'),
        ('Hyderabad', 'Hyderabad'),
        ('Delhi', 'Delhi'),
        ('Chennai', 'Chennai'),
        ('Other', 'Other'),
    ]

    DISTANCE_CHOICES = [
        (5, '5 km'),
        (10, '10 km'),
        (25, '25 km'),
        (50, '50 km'),
        (100, '100 km'),
        (0, 'Any distance'),
    ]

    EXPERIENCE_CHOICES = [
        ('Fresher', 'Fresher'),
        ('0-1', '0–1 years'),
        ('1-2', '1–2 years'),
        ('2-3', '2–3 years'),
        ('3-5', '3–5 years'),
        ('5+', '5+ years'),
    ]

    JOB_TYPE_CHOICES = [
        ('Full-time', 'Full-time'),
        ('Part-time', 'Part-time'),
        ('Internship', 'Internship'),
        ('Remote', 'Remote'),
        ('Hybrid', 'Hybrid'),
    ]

    KEYWORD_CHOICES = [
        ('Python Developer', 'Python Developer'),
        ('Django Developer', 'Django Developer'),
        ('Data Analyst', 'Data Analyst'),
        ('Software Tester', 'Software Tester'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    cities = models.JSONField(default=list)
    distance = models.IntegerField(
        choices=DISTANCE_CHOICES,
        default=0
    )
    experience = models.CharField(
        max_length=20,
        choices=EXPERIENCE_CHOICES,
        default='Fresher'
    )
    min_salary = models.IntegerField(null=True, blank=True)
    max_salary = models.IntegerField(null=True, blank=True)
    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE_CHOICES,
        default='Full-time'
    )
    keyword = models.CharField(
        max_length=100,
        choices=KEYWORD_CHOICES,
        default='Python Developer'
    )

    def __str__(self):
        return f"{self.user.username} - Job Preferences"