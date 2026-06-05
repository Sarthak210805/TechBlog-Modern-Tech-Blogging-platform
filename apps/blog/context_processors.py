from .models import Category, Tag, BlogPost


def global_context(request):
    return {
        'all_categories': Category.objects.all(),
        'all_tags': Tag.objects.all()[:20],
        'trending_posts': BlogPost.objects.filter(
            status='published', is_trending=True
        )[:5],
    }
