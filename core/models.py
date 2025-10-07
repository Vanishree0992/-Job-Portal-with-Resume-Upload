from django.db import models
from django.contrib.auth.models import User

# ---------------- Jobs ---------------- #
class Job(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    last_date = models.DateField()

    def __str__(self):
        return self.title

# ---------------- Resumes ---------------- #
class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to="resumes/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} Resume"

# ---------------- Interview ---------------- #
class Interview(models.Model):
    candidate = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    interview_date = models.DateTimeField()
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.candidate.username} - {self.job.title}"
