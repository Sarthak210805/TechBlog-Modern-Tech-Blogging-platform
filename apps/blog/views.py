from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count, F
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import BlogPost, Category, Tag
from .forms import BlogPostForm
from django.http import JsonResponse
from apps.engagement.models import Like, Comment, Bookmark, BlogView
import re


def home_view(request):
    featured = BlogPost.objects.filter(
        status='published', is_featured=True
    ).select_related('author', 'category')[:4]
    trending = BlogPost.objects.filter(
        status='published', is_trending=True
    ).select_related('author', 'category')[:6]
    latest = BlogPost.objects.filter(
        status='published'
    ).select_related('author', 'category')[:9]
    categories = Category.objects.all()[:6]
    return render(request, 'home.html', {
        'featured_posts': featured,
        'trending_posts': trending,
        'latest_posts': latest,
        'categories': categories,
    })


def blog_list_view(request):
    posts_list = BlogPost.objects.filter(
        status='published'
    ).select_related('author', 'category').prefetch_related('tags')
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    tag_slug = request.GET.get('tag', '')
    if query:
        posts_list = posts_list.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(excerpt__icontains=query) |
            Q(author__username__icontains=query)
        )
    if category_slug:
        posts_list = posts_list.filter(category__slug=category_slug)
    if tag_slug:
        posts_list = posts_list.filter(tags__slug=tag_slug)
    paginator = Paginator(posts_list, 12)
    page = request.GET.get('page', 1)
    try:
        posts = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        posts = paginator.page(1)
    return render(request, 'blog/blog_list.html', {
        'posts': posts,
        'query': query,
        'category_slug': category_slug,
        'tag_slug': tag_slug,
    })


def blog_detail_view(request, slug):
    post = get_object_or_404(
        BlogPost.objects.select_related('author', 'category').prefetch_related('tags'),
        slug=slug, status='published'
    )
    ip = request.META.get('REMOTE_ADDR', '')
    if not request.user.is_authenticated or (
        request.user.is_authenticated and
        not BlogView.objects.filter(blog=post, user=request.user).exists()
    ):
        BlogView.objects.create(
            blog=post,
            user=request.user if request.user.is_authenticated else None,
            ip_address=ip
        )
        BlogPost.objects.filter(pk=post.pk).update(views_count=F('views_count') + 1)
    comments = Comment.objects.filter(blog=post, parent=None).select_related('user')
    is_liked = False
    is_bookmarked = False
    if request.user.is_authenticated:
        is_liked = Like.objects.filter(user=request.user, blog=post).exists()
        is_bookmarked = Bookmark.objects.filter(user=request.user, blog=post).exists()
    return render(request, 'blog/blog_detail.html', {
        'post': post,
        'comments': comments,
        'is_liked': is_liked,
        'is_bookmarked': is_bookmarked,
    })


@login_required
def blog_create_view(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()
            messages.success(request, 'Blog post created!')
            return redirect('blog_detail', slug=post.slug)
    else:
        form = BlogPostForm()
    return render(request, 'blog/blog_form.html', {
        'form': form, 'title': 'Create Blog Post'
    })


@login_required
def blog_update_view(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    if post.author != request.user and not request.user.is_superuser:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('blog_detail', slug=slug)
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blog post updated!')
            return redirect('blog_detail', slug=post.slug)
    else:
        form = BlogPostForm(instance=post)
    return render(request, 'blog/blog_form.html', {
        'form': form, 'title': 'Edit Blog Post', 'post': post
    })


@login_required
def blog_delete_view(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    if post.author != request.user and not request.user.is_superuser:
        messages.error(request, 'Permission denied.')
        return redirect('blog_detail', slug=slug)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Blog post deleted.')
        return redirect('user_dashboard')
    return render(request, 'blog/blog_confirm_delete.html', {'post': post})


@login_required
def ai_summarize_view(request):
    if request.method == 'POST':
        content = request.POST.get('content', '')
        if not content:
            return JsonResponse({'error': 'No content provided'}, status=400)
        
        # Simulated AI Summarizer: Extract the first 2-3 meaningful sentences
        # Strip markdown and HTML basic tags
        clean_content = re.sub(r'<[^>]+>', '', content)
        clean_content = re.sub(r'[#*`_]', '', clean_content)
        
        # Split into sentences using regex
        sentences = re.split(r'(?<=[.!?])\s+', clean_content.strip())
        
        # Take first 2 sentences if available
        summary_sentences = sentences[:2] if len(sentences) >= 2 else sentences
        summary = ' '.join(summary_sentences)
        
        # Ensure it's not too long for the excerpt field
        if len(summary) > 200:
            summary = summary[:197] + '...'
            
        return JsonResponse({'summary': summary})
    return JsonResponse({'error': 'Invalid method'}, status=405)
