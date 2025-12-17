from django.urls import path
from .views import login_view, signup_view, acc_dashboard,logout_view

urlpatterns = [
    path("login/", login_view, name="login"),
    path("signup/", signup_view, name="signup"),
    path("dashboard/", acc_dashboard, name="dashboard"),
    path('logout/', logout_view, name='logout'),  # logout URL

]