from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# -----------------------
# REGISTER (CREATE ACCOUNT)
# -----------------------
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # check empty fields
        if not username or not password:
            messages.error(request, "All fields are required")
            return render(request, "auth/signup.html")

        # password match check
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return render(request, "auth/signup.html")

        # user exists check
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, "auth/signup.html")

        # create user
        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully! Please login.")
        return redirect("login")

    return render(request, "auth/signup.html")


# -----------------------
# LOGIN VIEW
# -----------------------
def login_view(request):
    return render(request, "login.html")


# -----------------------
# DASHBOARD VIEW
# -----------------------
@login_required
def dashboard(request):
    user = request.user

    if user.is_superuser:
        role = "admin"
    elif user.is_staff:
        role = "staff"
    else:
        role = "student"

    return render(request, "documents/dashboard.html", {
        "role": role,
        "total_docs": 0,
        "pending": 0,
        "forwarded": 0,
        "approved": 0,
        "rejected": 0,
    })


# -----------------------
# DOCUMENT LIST
# -----------------------
def document_list(request):
    return render(request, "documents/list.html")

