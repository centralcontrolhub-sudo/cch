from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.CharField(max_length=122)
    subject = models.CharField(max_length=122)
    desc = models.TextField()
    date =models.DateField()
    def __str__(self):
        return self.name

class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    



class Profile(models.Model):
    ACCOUNT_TYPES = [
        ('free', 'Free'),
        ('pro', 'Pro'),
        ('enterprise', 'Enterprise'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES, default='free')
    created_at = models.DateTimeField(default=timezone.now)  # Date of account creation
    last_active = models.DateTimeField(default=timezone.now) # Last active date

    def __str__(self):
        return f"{self.user.username} Profile"