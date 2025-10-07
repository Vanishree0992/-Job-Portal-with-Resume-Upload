from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone
from .models import Job, Resume, Interview
from .forms import RegisterForm, JobForm, ResumeForm, InterviewForm

# ---------------- Home / Dashboard ---------------- #
def home(request):
    """Homepage or dashboard"""
    jobs = Job.objects.all().order_by("-created_at")[:5]
    context = {"jobs": jobs}
    return render(request, "core/home.html", context)

# ---------------- Authentication ---------------- #
def login_view(request):
    """Login user"""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect("core:home")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "core/login.html")

@login_required
def logout_view(request):
    """Logout user"""
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect("core:login")

def register_view(request):
    """Register new job seeker"""
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created! You can login now.")
            return redirect("core:login")
    else:
        form = RegisterForm()
    return render(request, "core/register.html", {"form": form})

# ---------------- Jobs ---------------- #
@login_required
def job_list(request):
    jobs = Job.objects.all().order_by("-created_at")
    return render(request, "core/job_list.html", {"jobs": jobs})

@login_required
def job_add(request):
    """Employers can add jobs"""
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            messages.success(request, "Job posted successfully!")
            return redirect("core:job_list")
    else:
        form = JobForm()
    return render(request, "core/job_form.html", {"form": form})

@login_required
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, "core/job_detail.html", {"job": job})

# ---------------- Resumes ---------------- #
@login_required
def resume_list(request):
    """List all resumes (for employers)"""
    resumes = Resume.objects.all().order_by("-uploaded_at")
    return render(request, "core/resume_list.html", {"resumes": resumes})

@login_required
def resume_upload(request):
    """Job seeker uploads resume"""
    if request.method == "POST":
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            messages.success(request, "Resume uploaded successfully!")
            return redirect("core:resume_list")
    else:
        form = ResumeForm()
    return render(request, "core/resume_form.html", {"form": form})

# ---------------- Interview Scheduling ---------------- #
@login_required
def interview_schedule(request):
    """Schedule interviews for shortlisted candidates"""
    if request.method == "POST":
        form = InterviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Interview scheduled successfully!")
            return redirect("core:home")
    else:
        form = InterviewForm()
    return render(request, "core/interview_form.html", {"form": form})
