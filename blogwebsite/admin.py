from django.contrib.admin import AdminSite
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from django.template.response import TemplateResponse
from django.urls import path
from apps.blog.models import BlogPost, Category, Tag
from apps.accounts.models import UserProfile
from apps.engagement.models import Like, Comment, Bookmark, BlogView
from apps.blog.admin import BlogPostAdmin, CategoryAdmin, TagAdmin
from apps.accounts.admin import UserProfileAdmin
from apps.engagement.admin import LikeAdmin, CommentAdmin, BookmarkAdmin, BlogViewAdmin


class BlogAdminSite(AdminSite):
    site_header = 'Blog Administration'
    site_title = 'Blog Admin'
    index_title = 'Dashboard'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('dashboard-stats/', self.admin_view(self.dashboard_stats_view), name='dashboard-stats'),
        ]
        return custom_urls + urls

    def dashboard_stats_view(self, request):
        stats = {
            'total_posts': BlogPost.objects.count(),
            'published_posts': BlogPost.objects.filter(status='published').count(),
            'draft_posts': BlogPost.objects.filter(status='draft').count(),
            'total_users': User.objects.count(),
            'total_categories': Category.objects.count(),
            'total_tags': Tag.objects.count(),
            'total_comments': Comment.objects.count(),
            'total_likes': Like.objects.count(),
            'total_views': BlogView.objects.count(),
            'total_bookmarks': Bookmark.objects.count(),
            'featured_posts': BlogPost.objects.filter(is_featured=True).count(),
            'trending_posts': BlogPost.objects.filter(is_trending=True).count(),
        }
        return TemplateResponse(request, 'admin/dashboard_stats.html', {
            'stats': stats,
            **self.each_context(request),
        })

    def index(self, request, extra_context=None):
        stats = {
            'total_posts': BlogPost.objects.count(),
            'published_posts': BlogPost.objects.filter(status='published').count(),
            'draft_posts': BlogPost.objects.filter(status='draft').count(),
            'total_users': User.objects.count(),
            'total_categories': Category.objects.count(),
            'total_tags': Tag.objects.count(),
            'total_comments': Comment.objects.count(),
            'total_likes': Like.objects.count(),
            'total_views': BlogView.objects.count(),
            'total_bookmarks': Bookmark.objects.count(),
            'featured_posts': BlogPost.objects.filter(is_featured=True).count(),
            'trending_posts': BlogPost.objects.filter(is_trending=True).count(),
        }
        extra_context = extra_context or {}
        extra_context['stats'] = stats
        return super().index(request, extra_context=extra_context)


admin_site = BlogAdminSite(name='blog_admin')

admin_site.register(User, UserAdmin)
admin_site.register(Group, GroupAdmin)
admin_site.register(BlogPost, BlogPostAdmin)
admin_site.register(Category, CategoryAdmin)
admin_site.register(Tag, TagAdmin)
admin_site.register(UserProfile, UserProfileAdmin)
admin_site.register(Like, LikeAdmin)
admin_site.register(Comment, CommentAdmin)
admin_site.register(Bookmark, BookmarkAdmin)
admin_site.register(BlogView, BlogViewAdmin)
