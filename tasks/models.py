from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    
    #status choices
    STATUS_CHOICES = [
        ('pending', 'ending'),
        ('in_progress', 'In_Progress'),
        ('completed', 'Completed'),
    ]

    # priority choices

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    # owner
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    # task details
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium'
    )

    # dates
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title 
    