#!/bin/bash
# ============================================================
#  setup.sh — Mohamed Asick Portfolio Django Setup
#  Run this once to set up the project
# ============================================================

echo "========================================="
echo " Portfolio Django Setup"
echo "========================================="

# 1. Install Django
echo "[1/5] Installing Django..."
pip install django --break-system-packages 2>/dev/null || pip install django

# 2. Run migrations
echo "[2/5] Creating database..."
python manage.py makemigrations portfolio
python manage.py migrate

# 3. Create superuser
echo "[3/5] Creating admin user..."
echo ""
echo "  You will now create your admin login credentials."
echo "  These are used to access /admin on your portfolio."
echo ""
python manage.py createsuperuser

# 4. Collect static files
echo "[4/5] Collecting static files..."
python manage.py collectstatic --noinput 2>/dev/null || true

echo ""
echo "========================================="
echo " Setup complete!"
echo "========================================="
echo ""
echo " Run the server:   python manage.py runserver"
echo " Portfolio:        http://127.0.0.1:8000/"
echo " Admin panel:      http://127.0.0.1:8000/admin/"
echo ""
