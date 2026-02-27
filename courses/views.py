from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import role_required
from courses.models import Course, Enrollment


def course_list(request):
    courses = Course.objects.select_related("teacher").order_by("quarter", "day_of_week", "time")
    my_courses = None
    enrolled_courses = None
    if request.user.is_authenticated:
        if request.user.is_teacher:
            my_courses = courses.filter(teacher=request.user)
            courses = courses.exclude(teacher=request.user)
        enrolled_ids = Enrollment.objects.filter(student=request.user).values_list("course_id", flat=True)
        enrolled_courses = courses.filter(pk__in=enrolled_ids)
        courses = courses.exclude(pk__in=enrolled_ids)
    return render(request, "courses/course_list.html", {
        "courses": courses,
        "my_courses": my_courses,
        "enrolled_courses": enrolled_courses,
    })


def course_detail(request, course_id: int):
    course = get_object_or_404(Course.objects.select_related("teacher").prefetch_related("sessions"), pk=course_id)
    enrolled = False
    if request.user.is_authenticated:
        enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()
    return render(request, "courses/course_detail.html", {"course": course, "enrolled": enrolled})


@login_required
def enroll(request, course_id: int):
    course = get_object_or_404(Course, pk=course_id)
    if course.is_full:
        messages.error(request, "This course is full.")
        return redirect("course_detail", course_id=course.pk)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    messages.success(request, f"You are enrolled in {course.title}.")
    return redirect("course_detail", course_id=course.pk)


@login_required
def unenroll(request, course_id: int):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == "POST":
        Enrollment.objects.filter(student=request.user, course=course).delete()
        messages.success(request, f"You have unenrolled from {course.title}.")
    return redirect("course_detail", course_id=course.pk)


@login_required
def course_roster(request, course_id: int):
    course = get_object_or_404(Course, pk=course_id)
    if not (request.user.is_admin or course.teacher == request.user):
        return HttpResponseForbidden("You can only view the roster for your own courses.")
    enrollments = course.enrollments.select_related("student").order_by("enrolled_at")
    return render(request, "courses/course_roster.html", {"course": course, "enrollments": enrollments})
