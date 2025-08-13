from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Profile

# 1️⃣ Create profile when new user is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# 2️⃣ Save profile when user object is saved
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

# 3️⃣ Update last_active when profile is saved
@receiver(post_save, sender=Profile)
def update_last_active(sender, instance, **kwargs):
    instance.last_active = timezone.now()
    instance.save()
