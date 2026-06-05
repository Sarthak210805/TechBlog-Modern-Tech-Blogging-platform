import os
import random
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blogwebsite.settings')
django.setup()

from django.contrib.auth.models import User
from apps.blog.models import Category, BlogPost, Tag
from apps.engagement.models import Comment, Like
from faker import Faker

fake = Faker()

def create_dummy_data():
    print("Creating dummy users...")
    users = []
    for _ in range(3):
        username = fake.user_name()
        email = fake.email()
        user, created = User.objects.get_or_create(username=username, email=email)
        if created:
            user.set_password('password123')
            user.save()
        users.append(user)

    print("Fetching categories...")
    categories = list(Category.objects.all())
    if not categories:
        print("No categories found. Run add_categories.py first.")
        return

    print("Creating tags...")
    tags = []
    for _ in range(10):
        tag, _ = Tag.objects.get_or_create(name=fake.word().capitalize())
        tags.append(tag)

    print("Creating dummy blog posts...")
    for _ in range(15):
        author = random.choice(users)
        category = random.choice(categories)
        title = fake.sentence(nb_words=6)
        content = "\n\n".join(fake.paragraphs(nb=5))
        excerpt = fake.text(max_nb_chars=200)
        
        post = BlogPost.objects.create(
            title=title,
            content=content,
            excerpt=excerpt,
            author=author,
            category=category,
            status='published',
            is_featured=random.choice([True, False, False]),
            is_trending=random.choice([True, False, False]),
            views_count=random.randint(10, 1000),
            likes_count=0,
            comment_count=0
        )
        post.tags.add(*random.sample(tags, k=random.randint(1, 4)))
        
        # Add likes
        num_likes = random.randint(0, 5)
        for _ in range(num_likes):
            like_user = random.choice(users)
            Like.objects.get_or_create(user=like_user, blog=post)
            
        # Add comments
        num_comments = random.randint(0, 4)
        for _ in range(num_comments):
            comment_user = random.choice(users)
            Comment.objects.create(user=comment_user, blog=post, content=fake.sentence())

    print("Successfully populated dummy blogs!")

if __name__ == "__main__":
    create_dummy_data()
