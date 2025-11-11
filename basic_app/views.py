from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from math import radians, sin, cos, sqrt, atan2
from .models import UserProfile, ServiceProvider


# ======================
#   AUTH VIEWS
# ======================

@csrf_exempt
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '').strip()
        password2 = request.POST.get('password2', '').strip()

        if not username or not email or not password1 or not password2:
            messages.error(request, 'All fields are required.')
            return redirect('signup')

        if len(password1) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return redirect('signup')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return redirect('signup')

        if "@" not in email or "." not in email:
            messages.error(request, 'Invalid email address.')
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email is already in use.')
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username is already in use.')
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        # Create empty profile
        UserProfile.objects.create(user=user)

        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login_page')

    return render(request, 'signup_view.html')


def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            profile = getattr(user, 'userprofile', None)
            if not profile or not profile.profession or not profile.profession.strip():
                return redirect('select_profession')
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("login_page")

    return render(request, "login_page.html")


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login_page")


# ======================
#   DASHBOARD + PROFILE
# ======================

@login_required(login_url='login_page')
def dashboard_view(request):
    return render(request, "dashboard.html")


@login_required(login_url='login_page')
def select_profession(request):
    user = request.user
    profile, _ = UserProfile.objects.get_or_create(user=user)

    if request.method == "POST":
        profession = request.POST.get("profession", "").strip()
        lat = request.POST.get("latitude", "").strip()
        lon = request.POST.get("longitude", "").strip()

        if not profession:
            messages.error(request, "Please select a profession.")
            return redirect('select_profession')

        try:
            lat = float(lat) if lat else None
        except ValueError:
            lat = None

        try:
            lon = float(lon) if lon else None
        except ValueError:
            lon = None

        profile.profession = profession
        profile.latitude = lat
        profile.longitude = lon
        profile.save()

        return redirect("dashboard")

    return render(request, "select_profession.html")


@login_required
def file_provider_page(request):
    return render(request, 'core/file_provider.html')


# ======================
#   NEARBY PROVIDERS
# ======================

def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # km
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

def nearby_providers(request):
    service = request.GET.get('service', '').strip()
    try:
        lat = float(request.GET.get('lat', 0))
        lon = float(request.GET.get('lon', 0))
    except ValueError:
        return JsonResponse({"error": "Invalid latitude/longitude"}, status=400)

    radius_km = float(request.GET.get('radius', 10))  # default 10 km

    if not service:
        return JsonResponse({"error": "Service type is required"}, status=400)

    providers = ServiceProvider.objects.filter(service_type__iexact=service)
    results = []

    for p in providers:
        if p.latitude is not None and p.longitude is not None:
            dist = haversine(lat, lon, p.latitude, p.longitude)
            # Temporarily comment out radius filter:
            # if dist <= radius_km:
            results.append({
                "name": p.name,
                "phone": p.phone,
                "address": p.address,
                "distance": round(dist, 2),
                "lat": p.latitude,
                "lon": p.longitude,
                "maps_url": f"https://www.google.com/maps/dir/{lat},{lon}/{p.latitude},{p.longitude}"
            })

    results = sorted(results, key=lambda x: x['distance'])
    return JsonResponse({"providers": results})



from django.shortcuts import render, redirect
from .models import Feedback
from django.contrib import messages

def feedback_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        service = request.POST.get('service')
        rating = request.POST.get('rating')
        comments = request.POST.get('comments')

        if name and email and service and rating:
            Feedback.objects.create(
                name=name,
                email=email,
                service=service,
                rating=rating,
                comments=comments
            )
            messages.success(request, "Thank you for your feedback!")
            return redirect('feedback')
        else:
            messages.error(request, "Please fill all required fields.")

    return render(request, 'feedback.html')


def servicess(request):
    return render(request,'servicess.html')