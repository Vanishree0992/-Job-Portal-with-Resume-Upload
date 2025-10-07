from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),       # function-based login
    path("logout/", views.logout_view, name="logout"),    # function-based logout
    path("register/", views.register_view, name="register"),

    # Jobs
    path("jobs/", views.home, name="job_list"),           # you can reuse home or create job_list view
    path("jobs/add/", views.job_add, name="job_add"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
    
    # Resumes
    path("resumes/", views.resume_list, name="resume_list"),  # need to create this view
    path("resumes/upload/", views.resume_upload, name="resume_upload"),
    
    # Interviews
    path("interviews/schedule/", views.interview_schedule, name="interview_schedule"),
]
