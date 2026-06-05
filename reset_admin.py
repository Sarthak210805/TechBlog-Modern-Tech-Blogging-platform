import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blogwebsite.settings')
django.setup()

from django.contrib.auth.models import User

# Check if admin already exists, if so reset password, if not create
try:
    user = User.objects.get(username='admin')
    user.set_password('admin123')
    user.is_superuser = True
    user.is_staff = True
    user.save()
    print("Admin user updated. Username: admin, Password: admin123")
except User.DoesNotExist:
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Admin user created. Username: admin, Password: admin123")
