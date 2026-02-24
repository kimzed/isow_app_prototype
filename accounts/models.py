from django.contrib.auth.models import AbstractUser
from django.db import models

ROLE_CHOICES = [
    ("student", "Student"),
    ("teacher", "Teacher"),
    ("admin", "Admin"),
]

ROLE_COLORS = {
    "student": {"nav": "bg-emerald-600", "badge": "bg-emerald-100 text-emerald-800"},
    "teacher": {"nav": "bg-blue-600", "badge": "bg-blue-100 text-blue-800"},
    "admin": {"nav": "bg-amber-600", "badge": "bg-amber-100 text-amber-800"},
}

PLAN_CHOICES = [
    ("12m", "12 months — €20.00"),
    ("6m", "6 months — €12.50"),
]

PLAN_PRICES = {
    "12m": "20.00",
    "6m": "12.50",
}


class Member(AbstractUser):
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="student")
    photo = models.ImageField(upload_to="photos/", blank=True)
    is_paid = models.BooleanField(default=False)

    @property
    def role_color(self) -> dict[str, str]:
        return ROLE_COLORS.get(self.role, ROLE_COLORS["student"])

    @property
    def is_teacher(self) -> bool:
        return self.role == "teacher"

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"


class Membership(models.Model):
    member = models.OneToOneField(Member, on_delete=models.CASCADE, related_name="membership")
    plan = models.CharField(max_length=3, choices=PLAN_CHOICES)
    start_date = models.DateField()
    end_date = models.DateField()
    paid = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"{self.member.username} — {self.get_plan_display()}"
