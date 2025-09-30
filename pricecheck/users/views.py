from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages

# Create your views here.

User = get_user_model()

def homee_view(request):
    return render(request, "market/index.html")


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        phone_number = request.POST.get("phone_number")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
        else:
            user = User.objects.create_user(username=username, password=password, phone=phone_number)
            login(request, user)
            return redirect("market:home")  # go to homepage

    return render(request, "users/signup.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)
            if user.role == "admin":
                return redirect("admins:admin_dashboard")  
            else:
                return redirect("market:add_price")  # normal trader
        else:
            messages.error(request, "Invalid email or password")

    return render(request, "users/login.html")


def logout_view(request):
        logout(request)  # Logs the user out
        return redirect("home")  # Redirect to home page after logout