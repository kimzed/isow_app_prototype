from django.urls import path

from courses import views

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("<int:course_id>/", views.course_detail, name="course_detail"),
    path("<int:course_id>/enroll/", views.enroll, name="enroll"),
    path("<int:course_id>/unenroll/", views.unenroll, name="unenroll"),
    path("<int:course_id>/roster/", views.course_roster, name="course_roster"),
]
