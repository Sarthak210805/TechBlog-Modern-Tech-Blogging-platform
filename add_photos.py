import os
import django
import urllib.request
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blogwebsite.settings')
django.setup()

from apps.blog.models import BlogPost

posts = BlogPost.objects.filter(featured_image__isnull=True) | BlogPost.objects.filter(featured_image='')

print(f"Found {posts.count()} posts without photos.")

for post in posts:
    print(f"Adding photo to: {post.title}")
    # Using a random seed based on post ID so we get consistent random images
    url = f"https://picsum.photos/seed/{post.id}/800/500"
    try:
        # User-Agent is sometimes required by picsum or other placeholder services
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        if response.status == 200:
            post.featured_image.save(f"featured_{post.id}.jpg", ContentFile(response.read()), save=True)
            print(" -> Success")
    except Exception as e:
        print(f" -> Failed: {e}")

print("Finished adding photos to blogs!")
