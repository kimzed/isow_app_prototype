from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from accounts.models import Member, Membership

admin.site.register(Member, UserAdmin)
admin.site.register(Membership)
