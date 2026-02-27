import json
from datetime import date, timedelta

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from accounts.decorators import role_required
from accounts.forms import CourseForm, MemberCreationForm
from accounts.models import PLAN_PRICES, Member, Membership
from courses.models import Course, CourseSession


def register(request):
    if request.method == "POST":
        form = MemberCreationForm(request.POST, request.FILES)
        if form.is_valid():
            member = form.save()
            plan = form.cleaned_data["plan"]
            today = timezone.now().date()
            months = 12 if plan == "12m" else 6
            Membership.objects.create(
                member=member,
                plan=plan,
                start_date=today,
                end_date=today + timedelta(days=30 * months),
            )
            login(request, member)
            return redirect("payment")
    else:
        form = MemberCreationForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile(request):
    membership = Membership.objects.filter(member=request.user).first()
    return render(request, "accounts/profile.html", {"membership": membership})


@login_required
def payment(request):
    membership = get_object_or_404(Membership, member=request.user)
    price = PLAN_PRICES.get(membership.plan, "20.00")
    return render(request, "accounts/payment.html", {"membership": membership, "price": price})


@login_required
def payment_confirm(request):
    membership = get_object_or_404(Membership, member=request.user)
    membership.paid = True
    membership.save()
    request.user.is_paid = True
    request.user.save()
    messages.success(request, "Payment successful! Your membership is now active.")
    return redirect("profile")


@role_required("admin")
def admin_panel(request):
    members = Member.objects.all().order_by("username")
    return render(request, "accounts/admin_panel.html", {"members": members})


@role_required("admin")
def toggle_role(request, member_id: int):
    member = get_object_or_404(Member, pk=member_id)
    if request.method == "POST":
        new_role = request.POST.get("role", "student")
        if new_role in ("student", "teacher", "admin"):
            member.role = new_role
            member.save()
            messages.success(request, f"{member.username} is now a {new_role}.")
    return redirect("admin_panel")


def _get_quarter_ranges_json() -> str:
    today = date.today()
    year = today.year if today.month >= 9 else today.year - 1
    return json.dumps({
        "Q1": {"start": f"{year}-09-01", "end": f"{year}-11-30"},
        "Q2": {"start": f"{year}-12-01", "end": f"{year + 1}-01-31"},
        "Q3": {"start": f"{year + 1}-02-01", "end": f"{year + 1}-04-30"},
        "Q4": {"start": f"{year + 1}-05-01", "end": f"{year + 1}-06-30"},
    })


@role_required("admin")
def create_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            teacher_id = form.cleaned_data.get("teacher") or request.user.pk
            teacher = get_object_or_404(Member, pk=teacher_id)
            course = Course.objects.create(
                title=form.cleaned_data["title"],
                description=form.cleaned_data["description"],
                teacher=teacher,
                day_of_week=form.cleaned_data["day_of_week"],
                time=form.cleaned_data["time"],
                quarter=form.cleaned_data["quarter"],
                location=form.cleaned_data["location"],
                max_students=form.cleaned_data["max_students"],
            )
            session_dates = request.POST.getlist("session_dates")
            CourseSession.objects.bulk_create([
                CourseSession(course=course, date=d) for d in session_dates
            ])
            messages.success(request, "Course created.")
            return redirect("course_list")
    else:
        form = CourseForm()
    teachers = Member.objects.filter(role__in=["teacher", "admin"])
    return render(request, "accounts/create_course.html", {
        "form": form,
        "teachers": teachers,
        "quarter_ranges_json": _get_quarter_ranges_json(),
    })


def home(request):
    return render(request, "home.html")
