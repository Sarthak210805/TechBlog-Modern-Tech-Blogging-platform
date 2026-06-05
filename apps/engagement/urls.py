from django.urls import path
from . import views

urlpatterns = [
    path('like/<int:blog_id>/', views.like_toggle_view, name='like_toggle'),
    path('comment/<int:blog_id>/', views.add_comment_view, name='add_comment'),
    path('comment/<int:comment_id>/delete/', views.delete_comment_view, name='delete_comment'),
    path('bookmark/<int:blog_id>/', views.bookmark_toggle_view, name='bookmark_toggle'),
]
