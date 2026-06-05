from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count, Sum, Q
from django.contrib.auth.models import User
from apps.blog.models import BlogPost, Category
from apps.engagement.models import Like, Comment, BlogView


@staff_member_required
def admin_dashboard_view(request):
    total_users = User.objects.count()
    total_posts = BlogPost.objects.count()
    total_published = BlogPost.objects.filter(status='published').count()
    total_comments = Comment.objects.count()
    total_likes = Like.objects.count()
    total_views = BlogView.objects.count()

    most_viewed = BlogPost.objects.filter(
        status='published'
    ).order_by('-views_count')[:5]

    most_liked = BlogPost.objects.filter(
        status='published'
    ).order_by('-likes_count')[:5]

    most_active_users = User.objects.annotate(
        post_count=Count('blog_posts')
    ).order_by('-post_count')[:5]

    top_categories = Category.objects.annotate(
        post_count=Count('blog_posts')
    ).order_by('-post_count')[:5]

    monthly_data = BlogPost.objects.filter(
        status='published'
    ).extra(
        select={'month': "strftime('%%m', published_at)"},
    ).values('month').annotate(
        count=Count('id')
    ).order_by('month')

    labels = []
    data = []
    for item in monthly_data:
        labels.append(f"Month {item['month']}")
        data.append(item['count'])

    chart_items = list(zip(labels, data))
    chart_max = max(data) if data else 1

    context = {
        'total_users': total_users,
        'total_posts': total_posts,
        'total_published': total_published,
        'total_comments': total_comments,
        'total_likes': total_likes,
        'total_views': total_views,
        'most_viewed': most_viewed,
        'most_liked': most_liked,
        'most_active_users': most_active_users,
        'top_categories': top_categories,
        'chart_items': chart_items,
        'chart_max': chart_max,
    }
    return render(request, 'dashboard/index.html', context)


@staff_member_required
def admin_users_view(request):
    users = User.objects.all().annotate(
        post_count=Count('blog_posts'),
        comment_count=Count('comments'),
    ).order_by('-date_joined')
    return render(request, 'dashboard/users.html', {'users': users})


@staff_member_required
def admin_blogs_view(request):
    posts = BlogPost.objects.select_related(
        'author', 'category'
    ).all().order_by('-created_at')
    return render(request, 'dashboard/blogs.html', {'posts': posts})


@staff_member_required
def admin_comments_view(request):
    comments = Comment.objects.select_related(
        'user', 'blog'
    ).all().order_by('-created_at')
    return render(request, 'dashboard/comments.html', {'comments': comments})


@staff_member_required
def admin_categories_view(request):
    categories = Category.objects.annotate(
        post_count=Count('blog_posts')
    ).order_by('-post_count')
    return render(request, 'dashboard/categories.html', {'categories': categories})


@staff_member_required
def admin_analytics_view(request):
    total_views = BlogView.objects.count()
    total_likes = Like.objects.count()
    total_users = User.objects.count()
    total_posts = BlogPost.objects.filter(status='published').count()

    most_viewed = BlogPost.objects.filter(
        status='published'
    ).order_by('-views_count')[:10]

    most_liked = BlogPost.objects.filter(
        status='published'
    ).order_by('-likes_count')[:10]

    category_data = Category.objects.annotate(
        post_count=Count('blog_posts')
    ).filter(post_count__gt=0)

    cat_labels = [c.name for c in category_data]
    cat_data = [c.post_count for c in category_data]

    cat_items = list(zip(cat_labels, cat_data))
    cat_max = max(cat_data) if cat_data else 1

    context = {
        'total_views': total_views,
        'total_likes': total_likes,
        'total_users': total_users,
        'total_posts': total_posts,
        'most_viewed': most_viewed,
        'most_liked': most_liked,
        'cat_items': cat_items,
        'cat_max': cat_max,
    }
    return render(request, 'dashboard/analytics.html', context)
