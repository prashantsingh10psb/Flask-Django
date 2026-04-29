#!/bin/bash
# ============================================================
#  Exam Portal - Setup & Run Script
# ============================================================

echo "📦 Installing Django..."
pip install django --break-system-packages -q

echo "🗄️  Running migrations..."
python manage.py makemigrations
python manage.py migrate

echo "👤 Creating superuser (admin / admin123)..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin / admin123')
else:
    print('Superuser already exists')
"

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 Starting server at http://127.0.0.1:8000"
echo "   Login: admin / admin123"
echo ""
python manage.py runserver
