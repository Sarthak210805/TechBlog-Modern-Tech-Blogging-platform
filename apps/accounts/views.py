from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import UserRegisterForm, UserLoginForm, UserUpdateForm, ProfileUpdateForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserRegisterForm()
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserLoginForm()
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                next_url = request.GET.get('next', 'home')
                messages.success(request, 'Logged in successfully!')
                return redirect(next_url)
            messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'Logged out successfully.')
    return redirect('home')


@login_required
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    posts = user.blog_posts.filter(status='published')[:5]
    return render(request, 'accounts/profile.html', {
        'profile_user': user,
        'posts': posts,
    })


@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Profile updated!')
            return redirect('profile', username=request.user.username)
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)
    return render(request, 'accounts/edit_profile.html', {
        'u_form': u_form,
        'p_form': p_form,
    })


@login_required
def dashboard_view(request):
    import json
    user = request.user
    posts = user.blog_posts.all().order_by('-created_at')
    total_posts = posts.count()
    total_likes = sum(p.likes_count for p in posts)
    total_comments = sum(p.comment_count for p in posts)
    total_views = sum(p.views_count for p in posts)
    liked_posts = user.likes.values_list('blog_id', flat=True)
    bookmarked_posts = user.bookmarks.values_list('blog_id', flat=True)

    # Prepare data for Chart.js
    chart_data = {
        'labels': [p.title[:20] + '...' if len(p.title) > 20 else p.title for p in posts],
        'views': [p.views_count for p in posts],
        'likes': [p.likes_count for p in posts],
        'comments': [p.comment_count for p in posts],
    }

    return render(request, 'accounts/dashboard.html', {
        'posts': posts,
        'total_posts': total_posts,
        'total_likes': total_likes,
        'total_comments': total_comments,
        'total_views': total_views,
        'liked_posts': set(liked_posts),
        'bookmarked_posts': set(bookmarked_posts),
        'chart_data_json': json.dumps(chart_data),
    })


@login_required
def change_password_view(request):
    from django.contrib.auth.forms import PasswordChangeForm
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed!')
            return redirect('profile', username=request.user.username)
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'accounts/change_password.html', {'form': form})
