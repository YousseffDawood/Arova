from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required

from .models import User, Role


# =========================
# LOGIN
# =========================
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        return render(
            request,
            "users/login.html",
            {"error": "Invalid username or password"}
        )

    return render(request, "users/login.html")


# =========================
# SIGN UP
# =========================
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        user_role = Role.objects.get(name="user")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=user_role
        )

        login(request, user)
        return redirect("home")

    return render(request, "users/sign_up.html")


# =========================
# ACCOUNT DASHBOARD
# =========================
@login_required
def acc_dashboard(request):
    # Only admins can access
    if not request.user.is_admin():
        return redirect("posts:home")  # redirect to home if not admin

    editor_role = Role.objects.get(name="editor")
    user_role = Role.objects.get(name="user")

    if request.method == "POST":
        user_id = request.POST.get("user_id")
        user_to_upgrade = get_object_or_404(
            User,
            id=user_id,
            role=user_role  # only normal users can be upgraded
        )
        user_to_upgrade.role = editor_role
        user_to_upgrade.save()
        return redirect("users:dashboard")

    # Only show users and editors
    users = User.objects.filter(role__name__in=["user", "editor"])

    return render(request, "users/acc_dashboard.html", {
        "users": users
    })

def logout_view(request):
    logout(request)
    return redirect('home')