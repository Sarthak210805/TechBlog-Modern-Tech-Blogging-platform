from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from . import dashboard_views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('dashboard/', views.dashboard_view, name='user_dashboard'),
    path('change-password/', views.change_password_view, name='change_password'),
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='accounts/password_reset.html'
    ), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='accounts/password_reset_done.html'
    ), name='password_reset_done'),
    path('password-reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/password_reset_confirm.html'
    ), name='password_reset_confirm'),
    path('password-reset/complete/', auth_views.PasswordResetCompleteView.as_view(
        template_name='accounts/password_reset_complete.html'
    ), name='password_reset_complete'),
    path('admin-dashboard/', dashboard_views.admin_dashboard_view, name='admin_dashboard'),
    path('admin-dashboard/users/', dashboard_views.admin_users_view, name='admin_users'),
    path('admin-dashboard/blogs/', dashboard_views.admin_blogs_view, name='admin_blogs'),
    path('admin-dashboard/comments/', dashboard_views.admin_comments_view, name='admin_comments'),
    path('admin-dashboard/categories/', dashboard_views.admin_categories_view, name='admin_categories'),
    path('admin-dashboard/analytics/', dashboard_views.admin_analytics_view, name='admin_analytics'),
]
