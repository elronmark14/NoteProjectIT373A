from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from notes.models import Category, Note

SAMPLE_NOTES = [
    ("Database normalization", "1NF, 2NF, 3NF: remove repeating groups and partial or transitive dependencies.", "Study", True),
    ("ERD checklist", "Entities, attributes, primary keys, relationships, cardinality.", "Study", False),
    ("Groceries", "Rice, eggs, coffee, garlic.", "Personal", False),
    ("Project ideas", "Portfolio update, Arduino traffic light.", "Projects", False),
    ("Meeting notes", "Final presentation schedule discussed.", "Work", False),
    ("Book list", "Two chapters of a systems design book.", "Personal", False),
    ("Django reminders", "Use get_object_or_404 with owner-filtered querysets.", "Study", True),
    ("Weekend plan", "Clean the room and back up files.", "Personal", False),
]


class Command(BaseCommand):
    help = "Create sample users, categories, and notes for testing."

    def handle(self, *args, **options):
        User = get_user_model()
        plans = [("alice", SAMPLE_NOTES), ("bob", SAMPLE_NOTES[:7])]

        for username, items in plans:
            user, created = User.objects.get_or_create(username=username)
            if created:
                user.set_password("testpass123")
                user.save()

            Note.objects.filter(owner=user).delete()  # safe to rerun

            for title, content, cat_name, pinned in items:
                category, _ = Category.objects.get_or_create(owner=user, name=cat_name)
                Note.objects.create(
                    owner=user,
                    title=title,
                    content=content,
                    category=category,
                    is_pinned=pinned,
                )

        self.stdout.write(self.style.SUCCESS(
            "Sample data ready. Users: alice, bob (password: testpass123)"
        ))