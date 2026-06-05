from django.db import models
from django.contrib.auth.models import User
from django.db.models import F


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    blog = models.ForeignKey('blog.BlogPost', on_delete=models.CASCADE, related_name='likes_set')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'blog')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} likes {self.blog.title}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            from apps.blog.models import BlogPost
            BlogPost.objects.filter(pk=self.blog_id).update(
                likes_count=F('likes_count') + 1
            )

    def delete(self, *args, **kwargs):
        blog_id = self.blog_id
        super().delete(*args, **kwargs)
        from apps.blog.models import BlogPost
        count = type(self).objects.filter(blog_id=blog_id).count()
        BlogPost.objects.filter(pk=blog_id).update(likes_count=count)


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    blog = models.ForeignKey('blog.BlogPost', on_delete=models.CASCADE, related_name='comments')
    parent = models.ForeignKey(
        'self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies'
    )
    content = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comment by {self.user.username} on {self.blog.title}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            from apps.blog.models import BlogPost
            BlogPost.objects.filter(pk=self.blog_id).update(
                comment_count=F('comment_count') + 1
            )

    def delete(self, *args, **kwargs):
        blog_id = self.blog_id
        super().delete(*args, **kwargs)
        from apps.blog.models import BlogPost
        count = type(self).objects.filter(blog_id=blog_id).count()
        BlogPost.objects.filter(pk=blog_id).update(comment_count=count)


class Bookmark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
    blog = models.ForeignKey('blog.BlogPost', on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'blog')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} bookmarked {self.blog.title}"


class BlogView(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    blog = models.ForeignKey('blog.BlogPost', on_delete=models.CASCADE, related_name='views_set')
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    viewed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-viewed_at']

    def __str__(self):
        return f"View on {self.blog.title}"
