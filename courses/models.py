from django.conf import settings
from django.db import models

DAY_CHOICES = [
    (0, "Monday"),
    (1, "Tuesday"),
    (2, "Wednesday"),
    (3, "Thursday"),
    (4, "Friday"),
    (5, "Saturday"),
    (6, "Sunday"),
]

QUARTER_CHOICES = [
    ("Q1", "Quarter 1 (Sep–Nov)"),
    ("Q2", "Quarter 2 (Nov–Jan)"),
    ("Q3", "Quarter 3 (Feb–Apr)"),
    ("Q4", "Quarter 4 (Apr–Jun)"),
]


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="courses_taught",
    )
    day_of_week = models.IntegerField(choices=DAY_CHOICES)
    time = models.TimeField()
    quarter = models.CharField(max_length=2, choices=QUARTER_CHOICES)
    location = models.CharField(max_length=200)
    max_students = models.PositiveIntegerField(default=30)

    def __str__(self) -> str:
        return self.title

    @property
    def schedule_display(self) -> str:
        return f"{self.get_day_of_week_display()}s at {self.time.strftime('%H:%M')}"

    @property
    def spots_left(self) -> int:
        return self.max_students - self.enrollments.count()

    @property
    def is_full(self) -> bool:
        return self.spots_left <= 0


class Enrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="enrollments",
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")

    def __str__(self) -> str:
        return f"{self.student.username} → {self.course.title}"


class CourseSession(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="sessions")
    date = models.DateField()

    class Meta:
        ordering = ["date"]
        unique_together = ("course", "date")

    def __str__(self) -> str:
        return f"{self.course.title} — {self.date}"
