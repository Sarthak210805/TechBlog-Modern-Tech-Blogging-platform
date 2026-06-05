from django.contrib import admin
from .models import Like, Comment, Bookmark, BlogView


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'blog_title', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'blog__title']
    list_select_related = ['user', 'blog']
    date_hierarchy = 'created_at'

    def blog_title(self, obj):
        return obj.blog.title
    blog_title.short_description = 'Blog Post'
    blog_title.admin_order_field = 'blog__title'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'blog_title', 'content_preview', 'parent', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'content', 'blog__title']
    list_select_related = ['user', 'blog', 'parent']
    date_hierarchy = 'created_at'

    def blog_title(self, obj):
        return obj.blog.title
    blog_title.short_description = 'Blog Post'
    blog_title.admin_order_field = 'blog__title'

    def content_preview(self, obj):
        if len(obj.content) > 80:
            return obj.content[:80] + '...'
        return obj.content
    content_preview.short_description = 'Content'


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ['user', 'blog_title', 'created_at']
    search_fields = ['user__username', 'blog__title']
    list_select_related = ['user', 'blog']
    date_hierarchy = 'created_at'

    def blog_title(self, obj):
        return obj.blog.title
    blog_title.short_description = 'Blog Post'
    blog_title.admin_order_field = 'blog__title'


@admin.register(BlogView)
class BlogViewAdmin(admin.ModelAdmin):
    list_display = ['blog_title', 'user', 'ip_address', 'viewed_at']
    list_filter = ['viewed_at']
    search_fields = ['blog__title', 'user__username', 'ip_address']
    list_select_related = ['blog', 'user']
    date_hierarchy = 'viewed_at'

    def blog_title(self, obj):
        return obj.blog.title
    blog_title.short_description = 'Blog Post'
    blog_title.admin_order_field = 'blog__title'
