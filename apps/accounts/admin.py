from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'bio_preview', 'joined_at', 'updated_at']
    search_fields = ['user__username', 'user__email', 'bio']
    list_select_related = ['user']
    fieldsets = [
        ('User Info', {
            'fields': ['user', 'bio', 'avatar']
        }),
        ('Social Links', {
            'fields': ['website', 'github', 'twitter', 'linkedin'],
            'classes': ['collapse']
        }),
    ]
    readonly_fields = ['joined_at', 'updated_at']

    def bio_preview(self, obj):
        if obj.bio and len(obj.bio) > 80:
            return obj.bio[:80] + '...'
        return obj.bio or '-'
    bio_preview.short_description = 'Bio'
