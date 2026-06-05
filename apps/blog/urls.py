from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('blogs/', views.blog_list_view, name='blog_list'),
    path('blog/create/', views.blog_create_view, name='blog_create'),
    path('blog/<slug:slug>/', views.blog_detail_view, name='blog_detail'),
    path('blog/<slug:slug>/edit/', views.blog_update_view, name='blog_update'),
    path('blog/<slug:slug>/delete/', views.blog_delete_view, name='blog_delete'),
    path('api/ai/summarize/', views.ai_summarize_view, name='ai_summarize'),
]
