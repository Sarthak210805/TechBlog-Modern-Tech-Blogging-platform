from django.contrib import admin
from .models import Category, Tag, BlogPost


class CommentInline(admin.TabularInline):
    from apps.engagement.models import Comment
    model = Comment
    extra = 0
    fields = ['user', 'content', 'created_at']
    readonly_fields = ['user', 'content', 'created_at']
    can_delete = True
    show_change_link = True
    max_num = 10


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'slug', 'post_count', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _post_count=admin.models.Count('blog_posts')
        )

    def post_count(self, obj):
        count = getattr(obj, '_post_count', obj.blog_posts.count())
        return count
    post_count.short_description = 'Posts'
    post_count.admin_order_field = '_post_count'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'slug', 'post_count', 'created_at']
    search_fields = ['name']

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _post_count=admin.models.Count('blog_posts')
        )

    def post_count(self, obj):
        count = getattr(obj, '_post_count', obj.blog_posts.count())
        return count
    post_count.short_description = 'Posts'
    post_count.admin_order_field = '_post_count'


@admin.action(description='Publish selected posts')
def make_published(modeladmin, request, queryset):
    from django.utils import timezone
    updated = queryset.filter(status='draft').update(
        status='published',
        published_at=timezone.now()
    )
    modeladmin.message_user(request, f'{updated} post(s) published.')


@admin.action(description='Draft selected posts')
def make_draft(modeladmin, request, queryset):
    updated = queryset.filter(status='published').update(status='draft')
    modeladmin.message_user(request, f'{updated} post(s) moved to draft.')


@admin.action(description='Feature selected posts')
def make_featured(modeladmin, request, queryset):
    updated = queryset.update(is_featured=True)
    modeladmin.message_user(request, f'{updated} post(s) featured.')


@admin.action(description='Unfeature selected posts')
def make_unfeatured(modeladmin, request, queryset):
    updated = queryset.update(is_featured=False)
    modeladmin.message_user(request, f'{updated} post(s) unfeatured.')


@admin.action(description='Mark selected as trending')
def make_trending(modeladmin, request, queryset):
    updated = queryset.update(is_trending=True)
    modeladmin.message_user(request, f'{updated} post(s) marked as trending.')


@admin.action(description='Unmark selected as trending')
def make_not_trending(modeladmin, request, queryset):
    updated = queryset.update(is_trending=False)
    modeladmin.message_user(request, f'{updated} post(s) unmarked as trending.')


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = [
        'title', 'author', 'category', 'status_badge',
        'is_featured', 'is_trending', 'views_count',
        'likes_count', 'comment_count', 'published_at'
    ]
    list_filter = ['status', 'is_featured', 'is_trending', 'category', 'created_at']
    search_fields = ['title', 'content', 'author__username']
    date_hierarchy = 'created_at'
    filter_horizontal = ['tags']
    list_editable = ['is_featured', 'is_trending']
    list_per_page = 25
    actions = [
        make_published, make_draft, make_featured,
        make_unfeatured, make_trending, make_not_trending
    ]
    inlines = [CommentInline]

    fieldsets = [
        ('Content', {
            'fields': ['title', 'slug', 'content', 'excerpt', 'featured_image']
        }),
        ('Organization', {
            'fields': ['author', 'category', 'tags']
        }),
        ('Status & Visibility', {
            'fields': ['status', 'is_featured', 'is_trending']
        }),
        ('Metadata', {
            'fields': ['views_count', 'likes_count', 'comment_count', 'published_at'],
            'classes': ['collapse']
        }),
    ]

    readonly_fields = ['views_count', 'likes_count', 'comment_count', 'published_at']

    def status_badge(self, obj):
        from django.utils.html import format_html
        if obj.status == 'published':
            return format_html(
                '<span style="background:#28a745;color:white;padding:3px 8px;'
                'border-radius:3px;font-size:11px;font-weight:600;">PUBLISHED</span>'
            )
        return format_html(
            '<span style="background:#6c757d;color:white;padding:3px 8px;'
            'border-radius:3px;font-size:11px;font-weight:600;">DRAFT</span>'
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
