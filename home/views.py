from django.shortcuts import render, redirect
from datetime import datetime
from django.contrib import messages
from django.utils import timezone

from home.models import Contact, Subscriber
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User

from .models import Profile


# Create your views here.
def index(request):
    return render(request, 'index.html')

def features(request):
    return render(request, 'features.html')

def pricing(request):
    return render(request, 'pricing.html')

def faqs(request):
    return render(request, 'faqs.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        desc = request.POST.get('desc')
        contact = Contact(name=name, email=email, subject=subject, desc=desc, date=datetime.today())
        contact.save()
    return render(request, 'contact.html')

def policy(request):
    return render(request, 'policy.html')

def terms(request):
    return render(request, 'terms.html')




def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Ensure only one user with this email exists
        try:
            user_obj = User.objects.get(email=email)
        except User.MultipleObjectsReturned:
            messages.error(request, "Multiple accounts found with this email.")
            return render(request, 'login.html')
        except User.DoesNotExist:
            messages.error(request, "Invalid email or password.")
            return render(request, 'login.html')

        # Authenticate user
        user = authenticate(username=user_obj.username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')  # Name of the URL that serves dashboard.html
        else:
            messages.error(request, "Invalid email or password.")
            return render(request, 'login.html')

    return render(request, 'login.html')






def signup(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email address already in use.")
            return redirect("signup")

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=fullname
        )

        auth_login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect("/dashboard")

    return render(request, "sign-up.html")


def dashboard(request):
    if request.user.is_anonymous:
        return redirect('/login')
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, 'dashboard.html', {'profile': profile})


def subscribe(request):
    if request.method == "POST":
        email = request.POST.get('email')
        if email:
            if Subscriber.objects.filter(email=email).exists():
                messages.info(request, "You are already subscribed.")
            else:
                Subscriber.objects.create(email=email)
                messages.success(request, "Thank you for subscribing!")
        else:
            messages.error(request, "Please enter a valid email.")
        return redirect(request.META.get('HTTP_REFERER', '/'))
    else:
        return redirect('/')

def logout(request):
    auth_logout(request)
    return redirect("/login")