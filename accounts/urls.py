from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from accounts import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
    path("payment/", views.payment, name="payment"),
    path("payment/confirm/", views.payment_confirm, name="payment_confirm"),
    path("admin-panel/", views.admin_panel, name="admin_panel"),
    path("admin-panel/toggle/<int:member_id>/", views.toggle_role, name="toggle_role"),
    path("create-course/", views.create_course, name="create_course"),
]
