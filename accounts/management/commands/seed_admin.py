from django.core.management.base import BaseCommand

from accounts.models import Member


class Command(BaseCommand):
    help = "Create the initial admin account for the demo."

    def handle(self, *args, **options):
        if Member.objects.filter(username="admin").exists():
            self.stdout.write("Admin account already exists.")
            return

        Member.objects.create_superuser(
            username="admin",
            email="admin@isow.nl",
            password="admin",
            first_name="ISOW",
            last_name="Admin",
            role="admin",
            is_paid=True,
        )
        self.stdout.write(self.style.SUCCESS("Admin account created (username: admin, password: admin)"))
