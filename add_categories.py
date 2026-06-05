import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blogwebsite.settings')
django.setup()

from apps.blog.models import Category

categories = [
    {"name": "Technology", "description": "All about tech trends and news."},
    {"name": "Web Development", "description": "HTML, CSS, JS and backend frameworks."},
    {"name": "Artificial Intelligence", "description": "Machine Learning, Deep Learning, and AI updates."},
    {"name": "Design", "description": "UI/UX design principles and tools."},
    {"name": "Programming", "description": "Software development and coding tips."}
]

for cat_data in categories:
    Category.objects.get_or_create(name=cat_data["name"], defaults={"description": cat_data["description"]})

print("Categories populated successfully.")
