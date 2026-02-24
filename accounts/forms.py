from django import forms
from django.contrib.auth.forms import UserCreationForm

from accounts.models import PLAN_CHOICES, Member
from courses.models import DAY_CHOICES, QUARTER_CHOICES


class MemberCreationForm(UserCreationForm):
    photo = forms.ImageField(required=False)
    plan = forms.ChoiceField(choices=PLAN_CHOICES, widget=forms.RadioSelect)

    class Meta:
        model = Member
        fields = ("username", "first_name", "last_name", "email", "photo", "plan")


class CourseForm(forms.Form):
    title = forms.CharField(max_length=200)
    description = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False)
    teacher = forms.IntegerField(widget=forms.HiddenInput(), required=False)
    day_of_week = forms.ChoiceField(choices=DAY_CHOICES)
    time = forms.TimeField(widget=forms.TimeInput(attrs={"type": "time"}))
    quarter = forms.ChoiceField(choices=QUARTER_CHOICES)
    location = forms.CharField(max_length=200)
    max_students = forms.IntegerField(min_value=1, initial=30)
