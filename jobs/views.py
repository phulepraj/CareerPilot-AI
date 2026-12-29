from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import (
    Job,
    JobSearchPreference,
    JobOpportunity,
    ApplicationAttempt
)
from .forms import JobSearchPreferenceForm
import os
import requests
from django.conf import settings
from django.shortcuts import get_object_or_404
from django.contrib import messages
import re
from .forms import CustomUserCreationForm

def home(request):
    return render(request, "jobs/home.html")

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Registration successful! Please log in with your new account."
            )

            return redirect("login")

    else:
        form = CustomUserCreationForm()

    return render(request, "jobs/register.html", {"form": form})
    
def matches_experience(job, experience):
    text = f"{job.job_role} {job.job_description}".lower()

    # Find experience requirements such as 4+ years or 2-3 years
    match = re.search(
        r'(\d+)\s*(?:[-–to]\s*(\d+)|\+)?\s*years?',
        text
    )

    # Handle jobs with no experience mentioned
    if not match:
        if experience == "Fresher":
            return "fresher" in text or "entry level" in text
        return False

    minimum = int(match.group(1))
    maximum = int(match.group(2)) if match.group(2) else minimum

    # Handle 4+ years
    if "+" in match.group(0):
        maximum = float("inf")

    ranges = {
        "Fresher": (0, 0),
        "0-1": (0, 1),
        "1-2": (1, 2),
        "2-3": (2, 3),
        "3-5": (3, 5),
        "5+": (5, float("inf")),
    }

    selected_min, selected_max = ranges.get(
        experience, (0, float("inf"))
    )

    # Check whether the job's experience range overlaps
    # with the selected preference
    return minimum <= selected_max and maximum >= selected_min

def extract_experience(title, description):
    text = f"{title} {description}".lower()

    if "fresher" in text or "entry level" in text:
        return "Fresher"

    patterns = [
        r'(?:total exp(?:erience)?|relevant experience|experience)\s*[-:]*\s*(\d+)\s*\+\s*years?',
        r'(\d+)\s*\+\s*years?',
        r'(\d+)\s*[-–to]+\s*(\d+)\s*years?',
        r'(\d+)\s*years?'
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(0).strip()

    return "Not specified"

@login_required
def dashboard(request):

    preference = JobSearchPreference.objects.filter(
        user=request.user
    ).first()

    live_jobs = []

    if preference:
        for city in preference.cities:

            results = fetch_jooble_jobs(
                preference.keyword,
                city
            )

            if results:
                for item in results:

                    apply_url = item.get('link')

                    if not apply_url:
                        continue

                    job, created = JobOpportunity.objects.update_or_create(
                        apply_url=apply_url,
                        defaults={
                            'company_name': item.get('company') or 'Company not disclosed',
                            'job_role': item.get('title', 'Unknown'),
                            'location': item.get('location', ''),
                            'salary': item.get('salary', ''),
                            'job_description': item.get('snippet', ''),
                            'source': 'Jooble',
                        }
                    )

                    if not matches_experience(job, preference.experience):
                        continue

                    job.experience_required = extract_experience(
                        job.job_role,
                        job.job_description
                    )
                    live_jobs.append(job)

    return render(
        request,
        "jobs/dashboard.html",
        {
            "jobs": live_jobs,
            "preference": preference,
        }
    )


def test_api_key(request):
    api_key = os.getenv("JOOBLE_API_KEY")

    if api_key:
        return HttpResponse("Jooble API key loaded successfully!")
    else:
        return HttpResponse("API key not found!")
    
def fetch_jooble_jobs(keyword, location):

    api_key = os.getenv("JOOBLE_API_KEY")

    url = f"https://in.jooble.org/api/{api_key}"
    
    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "keywords": keyword,
        "location": location
    }

    try:
        response = requests.post(
            url,
            json=data,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        result = response.json()
        return result.get("jobs", [])

    except requests.exceptions.RequestException as e:
        print("Jooble API Error:", e)
        return None
    
def test_jooble_search(request):

    jobs = fetch_jooble_jobs("Python Developer", "Pune")
    print("FIRST JOB DATA:", jobs[0] if jobs else "No jobs")

    if jobs is None:
        return HttpResponse("Jooble API request failed.")

    if not jobs:
        return HttpResponse("API connected, but no jobs found.")

    message = f"API connected successfully! Jobs found: {len(jobs)}"

    for job in jobs[:5]:
        message += f"<br>{job.get('title', 'Unknown role')} - {job.get('company', 'Unknown company')}"

    return HttpResponse(message)

@login_required
def job_preferences(request):

    preference, created = JobSearchPreference.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        form = JobSearchPreferenceForm(
            request.POST,
            instance=preference
        )

        if form.is_valid():
            form.save()
            return redirect('job_preferences')

    else:
        form = JobSearchPreferenceForm(instance=preference)

    return render(
        request,
        'jobs/job_preferences.html',
        {'form': form}
    )
    
@login_required
def apply_for_job(request, job_id):

    job = get_object_or_404(JobOpportunity, id=job_id)

    attempt, created = ApplicationAttempt.objects.get_or_create(
        user=request.user,
        job=job
    )

    if not created:
        attempt.save()

    return redirect(job.apply_url)

@login_required
def my_applications(request):
    applications = ApplicationAttempt.objects.filter(
        user=request.user
    ).select_related('job').order_by('-first_attempted_at')

    return render(request, 'jobs/my_applications.html', {
        'applications': applications,
        'status_choices': ApplicationAttempt.STATUS_CHOICES,
    })
    
@login_required
def my_profile(request):
    return render(request, 'jobs/my_profile.html')

@login_required
def update_application_status(request, application_id):
    application = get_object_or_404(
        ApplicationAttempt,
        id=application_id,
        user=request.user
    )

    if request.method == "POST":
        new_status = request.POST.get('status')

        valid_statuses = [
            'Attempted', 'Applied', 'Not Applied',
            'Interview', 'Selected', 'Rejected'
        ]

        if new_status in valid_statuses:
            application.status = new_status
            application.save()

    return redirect('my_applications')

