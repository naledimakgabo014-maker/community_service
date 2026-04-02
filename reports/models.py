from django.db import models
from django.contrib.auth.models import User

STATUS_CHOICES = [
    ('Reported', 'Reported'),
    ('Assigned', 'Assigned'),
    ('In Progress', 'In Progress'),
    ('Resolved', 'Resolved'),
]

class Issue(models.Model):
    reporter = models.ForeignKey(User, on_delete=models.CASCADE)
    issue_type = models.CharField(max_length=50)
    description = models.TextField()
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='issue_images/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Reported')

    def __str__(self):
        return f"{self.issue_type} reported by {self.reporter.username}"
