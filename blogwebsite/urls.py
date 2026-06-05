from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from blogwebsite.admin import admin_site

urlpatterns = [
    path('admin/', admin_site.urls),
    path('', include('apps.blog.urls')),
    path('', include('apps.accounts.urls')),
    path('', include('apps.engagement.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
