from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создаёт суперпользователя admin@mail.ru, если его ещё нет"

    def handle(self, *args, **options):
        User = get_user_model()

        if User.objects.filter(email="admin@mail.ru").exists():
            self.stdout.write(
                self.style.WARNING(
                    "Admin user with Email: admin@mail.ru already exists, skipping creation."
                )
            )
            return

        user = User.objects.create(
            email="admin@mail.ru",
            first_name="Admin",
            last_name="Admin",
            is_staff=True,
            is_superuser=True,
        )

        user.set_password("admin")
        user.save()

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created admin user with Email: {user.email}!"
            )
        )
