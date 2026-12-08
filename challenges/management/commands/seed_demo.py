import os

from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import User
from challenges.models import Challenge


DEMO_ACCOUNTS = (
    ('codequest_demo_admin', 'demo-admin@example.com', User.ROLE_ADMIN, 'DEMO_ADMIN_PASSWORD'),
    ('codequest_demo_student', 'demo-student@example.com', User.ROLE_STUDENT, 'DEMO_STUDENT_PASSWORD'),
)

DEMO_CHALLENGES = (
    ('Demo: Add two numbers', 'variables', 'easy',
     'Set x = 7 and y = 5. What does print(x + y) display?', '12'),
    ('Demo: Check a condition', 'conditions', 'easy',
     'With n = 9, print Yes if n is greater than 10 and No otherwise. What is printed?', 'No'),
    ('Demo: Sum a range', 'loops', 'medium',
     'What does print(sum(range(1, 5))) display?', '10'),
    ('Demo: Use a return value', 'functions', 'medium',
     'A function returns n * n + 1. What does print(f(4)) display?', '17'),
)


class Command(BaseCommand):
    help = 'Create two test-only web accounts and four working sample challenges.'

    @transaction.atomic
    def handle(self, *args, **options):
        for username, email, role, key in DEMO_ACCOUNTS:
            password = os.getenv(key)
            if not password:
                raise CommandError(f'{key} must be set before seeding demo accounts.')

            user, created = User.objects.select_for_update().get_or_create(
                username=username,
                defaults={
                    'email': email,
                    'role': role,
                    'first_name': 'CodeQuest',
                    'last_name': 'Demo',
                    'password': make_password(password),
                },
            )
            if user.role != role or user.is_staff or user.is_superuser:
                raise CommandError(f'{username} conflicts with an existing non-demo account.')
            if not created and not user.check_password(password):
                user.set_password(password)
                user.save(update_fields=['password'])
            if role == User.ROLE_ADMIN:
                admin = user

        for title, category, difficulty, description, answer in DEMO_CHALLENGES:
            Challenge.objects.get_or_create(
                title=title,
                created_by=admin,
                defaults={
                    'category': category,
                    'difficulty': difficulty,
                    'description': description,
                    'expected_output': answer,
                },
            )

        self.stdout.write(self.style.SUCCESS('Demo accounts and sample challenges are ready.'))
