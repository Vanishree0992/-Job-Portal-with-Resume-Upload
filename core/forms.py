from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Job, Resume, Interview

# ---------------- User Registration ---------------- #
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

# ---------------- Job Form ---------------- #
class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ["title", "description", "location", "last_date"]
        widgets = {
            "last_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

# ---------------- Resume Form ---------------- #
class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ["file"]

# ---------------- Interview Form ---------------- #
class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ["candidate", "job", "interview_date", "remarks"]
        widgets = {
            "interview_date": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "remarks": forms.Textarea(attrs={"rows": 3}),
        }
