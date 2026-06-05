from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from apps.blog.models import BlogPost
from .models import Like, Comment, Bookmark


@login_required
@require_POST
def like_toggle_view(request, blog_id):
    blog = get_object_or_404(BlogPost, pk=blog_id, status='published')
    like, created = Like.objects.get_or_create(user=request.user, blog=blog)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    blog.refresh_from_db()
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'liked': liked, 'count': blog.likes_count})
    return redirect('blog_detail', slug=blog.slug)


@login_required
@require_POST
def add_comment_view(request, blog_id):
    blog = get_object_or_404(BlogPost, pk=blog_id, status='published')
    content = request.POST.get('content', '').strip()
    parent_id = request.POST.get('parent_id')
    if not content:
        messages.error(request, 'Comment cannot be empty.')
        return redirect('blog_detail', slug=blog.slug)
    if parent_id:
        parent = get_object_or_404(Comment, pk=parent_id, blog=blog)
        Comment.objects.create(user=request.user, blog=blog, parent=parent, content=content)
    else:
        Comment.objects.create(user=request.user, blog=blog, content=content)
    messages.success(request, 'Comment added!')
    return redirect('blog_detail', slug=blog.slug)


@login_required
@require_POST
def delete_comment_view(request, comment_id):
    comment = get_object_or_404(Comment, pk=comment_id)
    if comment.user != request.user and not request.user.is_superuser:
        messages.error(request, 'Permission denied.')
        return redirect('blog_detail', slug=comment.blog.slug)
    blog_slug = comment.blog.slug
    comment.delete()
    messages.success(request, 'Comment deleted.')
    return redirect('blog_detail', slug=blog_slug)


@login_required
@require_POST
def bookmark_toggle_view(request, blog_id):
    blog = get_object_or_404(BlogPost, pk=blog_id)
    bookmark, created = Bookmark.objects.get_or_create(user=request.user, blog=blog)
    if not created:
        bookmark.delete()
        bookmarked = False
    else:
        bookmarked = True
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'bookmarked': bookmarked})
    return redirect('blog_detail', slug=blog.slug)
